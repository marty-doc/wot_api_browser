# gui.shared.utils.requesters.StatsRequester runtime API

- Module: gui.shared.utils.requesters.StatsRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:43Z
- Symbols: 325
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.StatsRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "Currency", 
    "DynamicMoney", 
    "ExtendedMoney", 
    "ILobbyContext", 
    "IStatsRequester", 
    "IWalletController", 
    "IWotPlusController", 
    "MIN_VEHICLE_LEVEL", 
    "Money", 
    "NationalGroupDataAccumulator", 
    "PremiumInfo", 
    "SPA_ATTRS", 
    "StatsRequester", 
    "_ADDITIONAL_XP_DATA_KEY", 
    "_ControllableXPData", 
    "absolute_import", 
    "dependency", 
    "iteritems", 
    "json", 
    "namedtuple", 
    "time_utils", 
    "typing"
  ]
}

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.utils.requesters.StatsRequester.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.StatsRequester.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.DynamicMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isDynCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.isSpecCompound

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.DynamicMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.DynamicMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

### gui.shared.utils.requesters.StatsRequester.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ExtendedMoney"
}

### gui.shared.utils.requesters.StatsRequester.ILobbyContext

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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext"
}

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.ILobbyContext", 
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

### gui.shared.utils.requesters.StatsRequester.IStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "SPA", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getCacheValue", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isTeamKiller", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.SPA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.accountDossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualBpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEquipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.additionalXPCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalWoTPlusXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyAppliedAdditionalXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.denunciationsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dummySessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.dynamicCurrencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.eliteVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeTankmenLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeVehiclesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getABGroup

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getCacheValue

- Kind: method
- Signature: (self, key, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDailyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDynamicMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMapsBlackList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevel

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevelByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMoneyExt

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getPlayTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyVehicleCrystals

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalVehicleLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.initialUnlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isAnonymousRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isEmergencyModeEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isResourcesConsumptionAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isSsrPlayEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.luiVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.money

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedRankedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.oldVehInvIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.piggyBank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.playLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.postProgressionXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.premiumInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.prestigeMilestonesAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.tankmenBerthsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.todayPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSellsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleTypeLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehiclesXPs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IStatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.utils.requesters.StatsRequester.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

### gui.shared.utils.requesters.StatsRequester.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

### gui.shared.utils.requesters.StatsRequester.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

### gui.shared.utils.requesters.StatsRequester.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

### gui.shared.utils.requesters.StatsRequester.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWalletController"
}

### gui.shared.utils.requesters.StatsRequester.IWotPlusController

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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.IWotPlusController", 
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

### gui.shared.utils.requesters.StatsRequester.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.StatsRequester.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.StatsRequester.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.StatsRequester.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money"
}

### gui.shared.utils.requesters.StatsRequester.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCD", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/premium_info.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo"
}

### gui.shared.utils.requesters.StatsRequester.PremiumInfo.update

- Kind: method
- Signature: (self, rawPremiumInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.PremiumInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawPremiumInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/premium_info.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.SPA_ATTRS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANONYM_RESTRICTED", 
    "GOLFISH_BONUS_APPLIED", 
    "LOGGING_ENABLED", 
    "RSS", 
    "STEAM_ALLOW", 
    "USER_COUNTRY", 
    "toClientAttrs"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.StatsRequester.SPA_ATTRS.toClientAttrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.SPA_ATTRS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "SPA", 
    "_preprocessValidData", 
    "_requestCache", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getTelecomBundleId", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isSubscriptionEnabled", 
    "isTeamKiller", 
    "lobbyContext", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs", 
    "wallet", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IStatsRequester"
  ]
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.SPA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.accountDossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualBpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEquipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.actualMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.additionalXPCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalWoTPlusXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyAppliedAdditionalXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.denunciationsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dummySessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.dynamicCurrencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.eliteVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeTankmenLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeVehiclesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getABGroup

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getDailyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getDynamicMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMapsBlackList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevel

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevelByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getMoneyExt

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getPlayTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getTelecomBundleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyVehicleCrystals

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.globalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.globalVehicleLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.initialUnlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isAnonymousRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isEmergencyModeEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isResourcesConsumptionAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isSsrPlayEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isSubscriptionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.luiVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.money

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedRankedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.oldVehInvIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.piggyBank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.playLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.postProgressionXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.premiumInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.prestigeMilestonesAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.tankmenBerthsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.todayPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSellsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleTypeLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester.StatsRequester.vehiclesXPs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester.StatsRequester"
}

### gui.shared.utils.requesters.StatsRequester._ADDITIONAL_XP_DATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ControllableXPData(vehicleID, bonusType, extraXP, extraFreeXP, extraTmenXP, isXPToTMan, premMask, dailyXPFactor)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusType", 
    "dailyXPFactor", 
    "extraFreeXP", 
    "extraTmenXP", 
    "extraXP", 
    "isXPToTMan", 
    "premMask", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ControllableXPData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ControllableXPData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraTmenXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.isXPToTMan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.premMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester._ControllableXPData.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.StatsRequester._ControllableXPData"
}

### gui.shared.utils.requesters.StatsRequester.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.StatsRequester.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Currency.convertExternal (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.DynamicMoney.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.DynamicMoney.isDynCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.DynamicMoney.isSpecCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.DynamicMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.ExtendedMoney.xp (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.SPA (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualGold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.attributes (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.entitlements (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalRating (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.money (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.playLimits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.restrictions (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IStatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IWalletController — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IWalletController.isAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IWalletController.isSyncing (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.IWalletController.status (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money._Money__convert (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money._copy (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money._setValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.apply (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.copy (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.exchange (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.get (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getNegative (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getPositive (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getShortage (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.getSignValue (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.hasMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.isSet (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.items (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.iterallitems (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.makeFrom (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.makeMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.replace (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.replaceAll (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toAbs (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toDictsList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toNonNegative (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.Money.toSignDict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.currencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.Money.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator.get (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.NationalGroupDataAccumulator — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.PremiumInfo.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.PremiumInfo.update (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.PremiumInfo.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.PremiumInfo.data (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.PremiumInfo.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.PremiumInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.SPA_ATTRS — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.SPA_ATTRS.toClientAttrs (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getTelecomBundleId (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester.StatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.SPA (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualGold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.attributes (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.credits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.entitlements (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.freeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.globalRating (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.gold (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isPremium (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isSubscriptionEnabled (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.money (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.playLimits (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.restrictions (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester.StatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester.StatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IStatsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester._ControllableXPData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester._ControllableXPData._make (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_METHOD → gui.shared.utils.requesters.StatsRequester._ControllableXPData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.bonusType (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraFreeXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraTmenXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.extraXP (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.isXPToTMan (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.premMask (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — DECLARES_PROPERTY → gui.shared.utils.requesters.StatsRequester._ControllableXPData.vehicleID (Runtime property descriptor)
- gui.shared.utils.requesters.StatsRequester._ControllableXPData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.StatsRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester — IMPORTS → json (Runtime module namespace reference)
- gui.shared.utils.requesters.StatsRequester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:43Z | runtime_introspection | Read-only REPL inventory: 325 symbols and 325 relationships.
