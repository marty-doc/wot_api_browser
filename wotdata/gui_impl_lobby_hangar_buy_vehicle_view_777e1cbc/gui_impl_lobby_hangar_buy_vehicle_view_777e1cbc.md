# gui.impl.lobby.hangar.buy_vehicle_view runtime API

- Module: gui.impl.lobby.hangar.buy_vehicle_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:04Z
- Symbols: 504
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.buy_vehicle_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 101, 
  "attribute_names": [
    "AccountSettings", 
    "BackportPopOverContent", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "BuyVehicleOptionModel", 
    "BuyVehicleView", 
    "BuyVehicleViewModel", 
    "BuyVehicleWindow", 
    "CONST_CONTAINER", 
    "Currency", 
    "CurrencySize", 
    "CurrencyType", 
    "CurrencyViewModel", 
    "DIALOG_BUTTON_ID", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquip", 
    "EventSystemEntity", 
    "GUI_ITEM_TYPE", 
    "I18nConfirmDialogMeta", 
    "IItemsCache", 
    "IPrbListener", 
    "IRentalsController", 
    "IRestoreController", 
    "ISoundEventChecker", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_PRICE_ZERO", 
    "ITradeInController", 
    "IWalletController", 
    "ItemPrice", 
    "List", 
    "LoadViewEvent", 
    "LobbyWindow", 
    "Money", 
    "MoneyBalance", 
    "NamedTuple", 
    "OpenLinkEvent", 
    "OptionState", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "REQ_CRITERIA", 
    "SFViewLoadParams", 
    "SYSTEM_MESSAGES", 
    "Settings", 
    "ShopBuyVehicleMetricsLogger", 
    "ShopEvent", 
    "ShopLogItemStates", 
    "SoftException", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "UNDEFINED_ITEM_CD", 
    "VEHICLE_TAGS", 
    "VIEW_ALIAS", 
    "VehicleBuyActionTypes", 
    "VehicleBuyEvent", 
    "VehicleBuyer", 
    "VehicleOptions", 
    "VehicleRenter", 
    "VehicleRestoreProcessor", 
    "VehicleSlotBuyer", 
    "VehicleTradeInProcessor", 
    "ViewEvent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "ZERO_MONEY", 
    "_COLLECTIBLE_VEHICLE_TUTORIAL", 
    "_ConsumableTagsInfo", 
    "_RentPopoverData", 
    "_TooltipExtraData", 
    "_TradeInPopoverData", 
    "_VP_SHOW_PREVIOUS_SCREEN_ON_SUCCESS_ALIASES", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "args2params", 
    "backport", 
    "constants", 
    "createPopOverData", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "fillVehicleModel", 
    "first", 
    "g_eventBus", 
    "g_playerEvents", 
    "getCollectibleVehiclesInInventory", 
    "getItemPriceCurrencies", 
    "logging", 
    "namedtuple", 
    "neutral", 
    "parseRentID", 
    "partial", 
    "showBuyGoldForVehicleWebOverlay", 
    "showI18nConfirmDialog", 
    "showTradeOffOverlay", 
    "showVehicleReceivedResultMessages"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._initialize

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIsPriceVisible", 
    "getName", 
    "getOptionState", 
    "getPriceType", 
    "getTitle", 
    "getTooltipType", 
    "price", 
    "setIcon", 
    "setIsPriceVisible", 
    "setName", 
    "setOptionState", 
    "setTitle", 
    "tooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIsPriceVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getOptionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIsPriceVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setOptionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_option_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "_BuyVehicleView__CREW_NOT_SELECTED_IDX", 
    "_BuyVehicleView__REPAIR_KIT_CONFIG_INDEX", 
    "_BuyVehicleView__actionType", 
    "_BuyVehicleView__canBuyConsumables", 
    "_BuyVehicleView__confirmGoldPrice", 
    "_BuyVehicleView__consumablesConfig", 
    "_BuyVehicleView__createAmmoOptionModel", 
    "_BuyVehicleView__createConsumablesOptionModel", 
    "_BuyVehicleView__createCrewOptionModel", 
    "_BuyVehicleView__createOptionModel", 
    "_BuyVehicleView__createSlotOptionModel", 
    "_BuyVehicleView__crewPrice", 
    "_BuyVehicleView__destroyWindow", 
    "_BuyVehicleView__fillBuyButtonLabel", 
    "_BuyVehicleView__fillInfo", 
    "_BuyVehicleView__fillOptions", 
    "_BuyVehicleView__fillPriceModel", 
    "_BuyVehicleView__fillRentInfo", 
    "_BuyVehicleView__fillTitle", 
    "_BuyVehicleView__fillTotalPrice", 
    "_BuyVehicleView__fillTradeInInfo", 
    "_BuyVehicleView__getAmmoIsAvailable", 
    "_BuyVehicleView__getAmmoItemPrice", 
    "_BuyVehicleView__getBackportTooltipData", 
    "_BuyVehicleView__getConsumable", 
    "_BuyVehicleView__getCrewIsAvailable", 
    "_BuyVehicleView__getObtainVehicleProcessor", 
    "_BuyVehicleView__getRestoreVehicleProcessor", 
    "_BuyVehicleView__getSlotIsAvailable", 
    "_BuyVehicleView__getTotalItemPrice", 
    "_BuyVehicleView__getTradeInCTX", 
    "_BuyVehicleView__getVehiclePrice", 
    "_BuyVehicleView__hasFreePremiumCrew", 
    "_BuyVehicleView__hasFreeSlots", 
    "_BuyVehicleView__hasTradeInWidget", 
    "_BuyVehicleView__inNationID", 
    "_BuyVehicleView__isAvailablePrice", 
    "_BuyVehicleView__isBuying", 
    "_BuyVehicleView__isGoldAutoPurchaseEnabled", 
    "_BuyVehicleView__isPurchaseCurrencyAvailable", 
    "_BuyVehicleView__isRentVisible", 
    "_BuyVehicleView__isRenting", 
    "_BuyVehicleView__isRestore", 
    "_BuyVehicleView__isToggleRentAndTradeInState", 
    "_BuyVehicleView__isTradeIn", 
    "_BuyVehicleView__isValidTradeOffSelected", 
    "_BuyVehicleView__itemsCache", 
    "_BuyVehicleView__moneyBalanceWidget", 
    "_BuyVehicleView__nationID", 
    "_BuyVehicleView__onBuyBtnClick", 
    "_BuyVehicleView__onClearTradeInVehicleToSell", 
    "_BuyVehicleView__onClientUpdated", 
    "_BuyVehicleView__onDisclaimerClick", 
    "_BuyVehicleView__onItemCacheSyncCompleted", 
    "_BuyVehicleView__onOptionClick", 
    "_BuyVehicleView__onRentTermSelected", 
    "_BuyVehicleView__onRestoreChange", 
    "_BuyVehicleView__onSelectTradeInVehicleToSell", 
    "_BuyVehicleView__onSuccess", 
    "_BuyVehicleView__onTradeInConfirmed", 
    "_BuyVehicleView__onTradeInVehicleToSellSelected", 
    "_BuyVehicleView__onWalletStatusChanged", 
    "_BuyVehicleView__onWindowClose", 
    "_BuyVehicleView__previousAlias", 
    "_BuyVehicleView__processReturnCallback", 
    "_BuyVehicleView__purchaseInProgress", 
    "_BuyVehicleView__rentals", 
    "_BuyVehicleView__requestForMoneyObtain", 
    "_BuyVehicleView__requestForMoneyObtainImpl", 
    "_BuyVehicleView__restore", 
    "_BuyVehicleView__returnAlias", 
    "_BuyVehicleView__returnCallback", 
    "_BuyVehicleView__selectedCardIdx", 
    "_BuyVehicleView__selectedOptions", 
    "_BuyVehicleView__selectedRentID", 
    "_BuyVehicleView__selectedRentIdx", 
    "_BuyVehicleView__setConsumables", 
    "_BuyVehicleView__shop", 
    "_BuyVehicleView__showVehicleInHangar", 
    "_BuyVehicleView__soundEventChecker", 
    "_BuyVehicleView__startTutorial", 
    "_BuyVehicleView__stats", 
    "_BuyVehicleView__tooltipPriceData", 
    "_BuyVehicleView__tradeIn", 
    "_BuyVehicleView__tradeInInProgress", 
    "_BuyVehicleView__tradeInProgress", 
    "_BuyVehicleView__tradeInVehicleToSell", 
    "_BuyVehicleView__uiMetricsLogger", 
    "_BuyVehicleView__updateBuyBtnData", 
    "_BuyVehicleView__updateFreePremiumCrew", 
    "_BuyVehicleView__updateIsEnoughStatus", 
    "_BuyVehicleView__usePreviousAlias", 
    "_BuyVehicleView__vehicle", 
    "_BuyVehicleView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_onLoading", 
    "consumablesPrice", 
    "consumablesToBuy", 
    "createPopOverContent", 
    "createToolTip", 
    "isWithAmmo", 
    "isWithConsumables", 
    "isWithCrew", 
    "isWithSlot", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__canBuyConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createAmmoOptionModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createConsumablesOptionModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createCrewOptionModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createOptionModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "optionName", 
      "itemPrice", 
      "icon", 
      "title", 
      "customState", 
      "tooltipHeader", 
      "tooltipBody", 
      "isPriceVisible", 
      "needToSave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 1081, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createSlotOptionModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillBuyButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillPriceModel

- Kind: method
- Signature: (self, priceModel, itemPrice, tooltipKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "priceModel", 
      "itemPrice", 
      "tooltipKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillRentInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTradeInInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoIsAvailable

- Kind: method
- Signature: (self, ammoPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoItemPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getConsumable

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getCrewIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getObtainVehicleProcessor

- Kind: method
- Signature: (self, crewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getRestoreVehicleProcessor

- Kind: method
- Signature: (self, crewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getSlotIsAvailable

- Kind: method
- Signature: (self, slotPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTotalItemPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTradeInCTX

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getVehiclePrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasTradeInWidget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isAvailablePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "reservedMoney"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.money.Money>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isBuying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isPurchaseCurrencyAvailable

- Kind: method
- Signature: (self, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRentVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRenting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRestore

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isToggleRentAndTradeInState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isValidTradeOffSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onBuyBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClearTradeInVehicleToSell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClientUpdated

- Kind: method
- Signature: (self, diff, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onDisclaimerClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onItemCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onOptionClick

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRentTermSelected

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRestoreChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSelectTradeInVehicleToSell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInConfirmed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInVehicleToSellSelected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWindowClose

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__processReturnCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtain

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtainImpl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__setConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__showVehicleInHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__startTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateBuyBtnData

- Kind: method
- Signature: (self, totalPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateFreePremiumCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateIsEnoughStatus

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesToBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACTION_PRICE_TOOLTIP", 
    "BUYING_RENT_IDX", 
    "RENTAL_TERM_SELECTION_POPOVER", 
    "RENT_NOT_SELECTED_IDX", 
    "SELECTED_VEHICLE_TRADEOFF_TOOLTIP", 
    "TRADE_IN_INFO_NOT_AVAILABLE_TOOLTIP", 
    "TRADE_IN_INFO_TOOLTIP", 
    "TRADE_IN_STATE_NOT_AVAILABLE_TOOLTIP", 
    "VEHICLE_NOT_SELECTED_CD", 
    "VEHICLE_SELL_CONFIRMATION_POPOVER", 
    "_initialize", 
    "buyButtonTooltip", 
    "getBuyButtonLabel", 
    "getBuyButtonTooltipType", 
    "getHasDisclaimer", 
    "getHasTradeInGoldConfirmation", 
    "getHasTradeInVehiclesToSelect", 
    "getHasTradeInWidget", 
    "getIsBuyButtonEnabled", 
    "getIsRentAvailable", 
    "getIsRestore", 
    "getOptions", 
    "getOptionsType", 
    "getRentButtonLabel", 
    "getTitle", 
    "getTotalsType", 
    "getTradeInVehicleToSellType", 
    "getVehicleType", 
    "onBackClick", 
    "onBuyBtnClick", 
    "onClearTradeInVehicleToSell", 
    "onCloseBtnClick", 
    "onDisclaimerClick", 
    "onOptionClick", 
    "onSelectTradeInVehicleToSell", 
    "setBuyButtonLabel", 
    "setHasDisclaimer", 
    "setHasTradeInGoldConfirmation", 
    "setHasTradeInVehiclesToSelect", 
    "setHasTradeInWidget", 
    "setIsBuyButtonEnabled", 
    "setIsRentAvailable", 
    "setIsRestore", 
    "setOptions", 
    "setRentButtonLabel", 
    "setTitle", 
    "totals", 
    "tradeInVehicleToSell", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.buyButtonTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInGoldConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInVehiclesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInWidget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsBuyButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRentAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getRentButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTotalsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTradeInVehicleToSellType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setBuyButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasDisclaimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInGoldConfirmation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInVehiclesToSelect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInWidget

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsBuyButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRentAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRestore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setOptions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setRentButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/buy_vehicle_view_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.totals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.tradeInVehicleToSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.Currency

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

### gui.impl.lobby.hangar.buy_vehicle_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Currency", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Currency", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Currency", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BIG", 
    "LARGE", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "ELITEXP", 
    "EQUIPCOIN", 
    "FREEXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDiscountValue", 
    "getIsDiscount", 
    "getIsEnough", 
    "getShowPlus", 
    "getSize", 
    "getType", 
    "getValue", 
    "setDiscountValue", 
    "setIsDiscount", 
    "setIsEnough", 
    "setShowPlus", 
    "setSize", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsEnough

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getShowPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setDiscountValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsEnough

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setShowPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setSize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/currency_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.EasyTankEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.I18nConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache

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

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToSell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToBuy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController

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

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice", 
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
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice"
}

### gui.impl.lobby.hangar.buy_vehicle_view.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money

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

### gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money"
}

### gui.impl.lobby.hangar.buy_vehicle_view.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.Money", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MoneyBalance__WGMAvailableTooltipFactory", 
    "_MoneyBalance__WGMNotAvailableTooltipFactory", 
    "_MoneyBalance__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currenciesList", 
    "_finalize", 
    "_initTooltips", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "_stats", 
    "_tooltips", 
    "_updateModel", 
    "_wallet", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._initTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance"
}

### gui.impl.lobby.hangar.buy_vehicle_view.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.OptionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams"
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1490, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "extra", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SYSTEM_MESSAGES.py", 
    "first_line": 3151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_itemStates", 
    "_uniqueItemCode", 
    "addItemState", 
    "clearItemStates", 
    "logVehiclePurchaseButtonClicked", 
    "onViewClosed", 
    "onViewOpen", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.addItemState

- Kind: method
- Signature: (self, itemState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.clearItemStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewClosed

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/loggers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIRM_TRADE_IN", 
    "SELECT_RENT_TERM", 
    "SHOP_ACTIVATED", 
    "SHOP_DATA_UNAVAILABLE", 
    "SHOP_DEACTIVATED", 
    "SHOP_ON_TIMER"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ShopLogItemStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_PRODUCT", 
    "PLATFORM_PRODUCT", 
    "WITHOUT_CREW", 
    "WITH_AMMO", 
    "WITH_EQUIPMENT", 
    "WITH_SLOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.hangar.buy_vehicle_view.UNDEFINED_ITEM_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.buy_vehicle_view.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyActionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BUY", 
    "DEFAULT", 
    "RENT", 
    "RESTORE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._errorHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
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

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getApplyingConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AMMO", 
    "CONSUMABLES", 
    "CREW", 
    "ORDER", 
    "SLOT", 
    "_VehicleOptions__FOR_SAVE", 
    "_VehicleOptions__SECTION_KEY", 
    "_VehicleOptions__ensureDataSectionExists", 
    "_validateValue", 
    "getDataSection", 
    "read", 
    "save", 
    "toggle", 
    "write"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._VehicleOptions__ensureDataSectionExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._validateValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.getDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.toggle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "value", 
      "needToSave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleRenter__getRentPrice", 
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._VehicleRenter__getRentPrice

- Kind: method
- Signature: (self, rentID, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentID", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getApplyingConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getSysMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleSlotBuyer__getSlotPrice", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleTradeInProcessor__tradeIn", 
    "_getBuyingFunc", 
    "_getPluginsList", 
    "_getPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getBuyingFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPluginsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

### gui.impl.lobby.hangar.buy_vehicle_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view._COLLECTIBLE_VEHICLE_TUTORIAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ConsumableTagsInfo(includedTags, excludedTags)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "excludedTags", 
    "includedTags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ConsumableTagsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ConsumableTagsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.excludedTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo"
}

### gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.includedTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo"
}

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_RentPopoverData(vehicleIntCD, selectedRentTerm)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "selectedRentTerm", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _RentPopoverData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _RentPopoverData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.selectedRentTerm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TooltipExtraData(key, itemType)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemType", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TooltipExtraData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TooltipExtraData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.itemType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TradeInPopoverData(confirmGoldPrice, tradeOffVehicleIntCD)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "confirmGoldPrice", 
    "tradeOffVehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TradeInPopoverData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TradeInPopoverData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData", 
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

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.confirmGoldPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.tradeOffVehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData"
}

### gui.impl.lobby.hangar.buy_vehicle_view._logger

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

### gui.impl.lobby.hangar.buy_vehicle_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.createPopOverData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.first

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

### gui.impl.lobby.hangar.buy_vehicle_view.g_playerEvents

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

### gui.impl.lobby.hangar.buy_vehicle_view.getCollectibleVehiclesInInventory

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

### gui.impl.lobby.hangar.buy_vehicle_view.getItemPriceCurrencies

- Kind: function
- Signature: (itemPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.namedtuple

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

### gui.impl.lobby.hangar.buy_vehicle_view.neutral

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/text_styles.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.parseRentID

- Kind: function
- Signature: (rentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentID"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.showBuyGoldForVehicleWebOverlay

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fullPrice", 
      "intCD", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.showI18nConfirmDialog

- Kind: function
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.showTradeOffOverlay

- Kind: function
- Signature: (parent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.buy_vehicle_view.showVehicleReceivedResultMessages

- Kind: function
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 88, 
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

- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIsPriceVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getOptionState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIsPriceVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setOptionState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.price (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.tooltip (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonTooltipType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInGoldConfirmation (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInVehiclesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInWidget (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsBuyButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRentAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptionsType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getRentButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTotalsType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTradeInVehicleToSellType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInGoldConfirmation (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInVehiclesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInWidget (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsBuyButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRentAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setRentButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.buyButtonTooltip (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.totals (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.tradeInVehicleToSell (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__canBuyConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createAmmoOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createConsumablesOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createCrewOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createSlotOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__destroyWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillRentInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTotalPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTradeInInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoItemPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getConsumable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getCrewIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getObtainVehicleProcessor (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getRestoreVehicleProcessor (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getSlotIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTotalItemPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTradeInCTX (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasFreeSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isAvailablePrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isBuying (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isPurchaseCurrencyAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRenting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isToggleRentAndTradeInState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isValidTradeOffSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onBuyBtnClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClearTradeInVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClientUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onDisclaimerClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onOptionClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRentTermSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRestoreChange (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSelectTradeInVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSuccess (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWindowClose (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__processReturnCallback (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtain (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtainImpl (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__setConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__showVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__startTutorial (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateBuyBtnData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateFreePremiumCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateIsEnoughStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasTradeInWidget (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRentVisible (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRestore (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isTradeIn (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesToBuy (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithAmmo (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithConsumables (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithSlot (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getDiscountValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsDiscount (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getShowPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getSize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setDiscountValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsDiscount (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setShowPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setSize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.EasyTankEquip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addListener (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow.getInstances (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money._copy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.apply (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.copy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.get (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.items (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.credits (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.Money.gold (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.OptionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.addItemState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.clearItemStates (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewClosed (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.reset (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopLogItemStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyActionTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._VehicleOptions__ensureDataSectionExists (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._validateValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.getDataSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.read (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.save (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.toggle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.write (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._VehicleRenter__getRentPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleBuyer (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getBuyingFunc (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.excludedTags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.includedTags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.selectedRentTerm (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.itemType (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.key (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — DECLARES_METHOD → gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.confirmGoldPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — DECLARES_PROPERTY → gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.tradeOffVehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.buy_vehicle_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → Settings (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:04Z | runtime_introspection | Read-only REPL inventory: 504 symbols and 500 relationships.
