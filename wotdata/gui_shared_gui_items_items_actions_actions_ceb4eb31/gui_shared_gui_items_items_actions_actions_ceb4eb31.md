# gui.shared.gui_items.items_actions.actions runtime API

- Module: gui.shared.gui_items.items_actions.actions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:30Z
- Symbols: 698
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.items_actions.actions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 189, 
  "attribute_names": [
    "AccountSettings", 
    "ActivateBoosterAction", 
    "AmmunitionBuyAndInstall", 
    "AsyncGUIItemAction", 
    "AutoFillVehicleLayoutProcessor", 
    "BUY_AND_ACTIVATE_TIMEOUT", 
    "BoosterActivator", 
    "BoosterBuyer", 
    "BuyAction", 
    "BuyAndActivateBooster", 
    "BuyAndExchangeStateEnum", 
    "BuyAndInstallBattleBoosters", 
    "BuyAndInstallBattleBoostersProcessor", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallConsumablesProcessor", 
    "BuyAndInstallItemAction", 
    "BuyAndInstallItemProcessor", 
    "BuyAndInstallOptDevices", 
    "BuyAndInstallShells", 
    "BuyAndInstallShellsProcessor", 
    "BuyAndInstallWithOptionalSellItemAction", 
    "BuyBattleAbilities", 
    "BuyBattleAbilitiesProcessor", 
    "BuyBerthsAction", 
    "BuyBoosterAction", 
    "BuyModuleMeta", 
    "BuyVehicleSlotAction", 
    "CachedItemAction", 
    "Callable", 
    "ChangeSetupEquipmentsIndex", 
    "ChangeVehicleNationAction", 
    "ChangeVehicleSetupEquipments", 
    "ConvertBlueprintFragmentAction", 
    "ConvertBlueprintFragmentProcessor", 
    "ConvertJunkTankmenAction", 
    "Currency", 
    "DeconstructMultOptDevice", 
    "DeconstructOptDevice", 
    "DialogsInterface", 
    "DiscardPairsProcessor", 
    "DiscardPostProgressionPairs", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXT_MONEY_ZERO", 
    "EquippedModernizedDeviceDestroyProcessor", 
    "ExchangeCreditsForSlotMeta", 
    "ExchangeCreditsSingleItemMeta", 
    "ExchangeXpMeta", 
    "FillAllTankmenSkillsAction", 
    "FillingAllUntrainedPerksProcessor", 
    "FrontlineInstallReserves", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GroupedItemAction", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGUIItemAction", 
    "IGoodiesCache", 
    "IGuiLoader", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "ITradeInController", 
    "IWotPlusController", 
    "InstallBattleAbilities", 
    "InstallBattleAbilitiesProcessor", 
    "InstallItemAction", 
    "ItemDeconstructSpec", 
    "ItemDeconstructionProcessorMessage", 
    "ItemSellSpec", 
    "LOG_ERROR", 
    "LocalSellModuleMeta", 
    "MAX_ITEMS_FOR_OPERATION", 
    "ModuleBuyAction", 
    "ModuleDeconstruct", 
    "ModuleSeller", 
    "ModuleUpgradeProcessor", 
    "Money", 
    "MultItemsDeconstructionProcessorMessage", 
    "MultipleModulesSeller", 
    "NATION_CHANGE_VIEWED", 
    "NO_TANKMAN", 
    "OptDeviceInstaller", 
    "OptDevicesInstaller", 
    "PREMIUM_BOOSTER_IDS", 
    "PurchasePairProcessor", 
    "PurchasePostProgressionPair", 
    "PurchasePostProgressionSteps", 
    "PurchaseStepsProcessor", 
    "PurchaseVehSkillTreeSteps", 
    "PurchaseVehSkillTreeStepsProcessor", 
    "QuickServiceTankmanEquip", 
    "QuickServiceTankmanEquipAction", 
    "R", 
    "REQ_CRITERIA", 
    "RemoveOptionalDevice", 
    "RequestCriteria", 
    "RequestState", 
    "ResetAllTankmenSkills", 
    "ResetAllTankmenSkillsAction", 
    "RestoreExchangeCreditsMeta", 
    "SYSTEM_MESSAGES", 
    "SellItemAction", 
    "SellMultipleItems", 
    "SetEquipmentSlotType", 
    "SetEquipmentSlotTypeProcessor", 
    "SoftException", 
    "SwitchPrebattleAmmoPanelAvailability", 
    "SwitchPrebattleAmmoPanelAvailabilityAction", 
    "SystemMessages", 
    "TankmanAddSkills", 
    "TankmanBerthsBuyer", 
    "TankmanBuyAndEquipAction", 
    "TankmanChangePassport", 
    "TankmanChangePassportAction", 
    "TankmanChangeRole", 
    "TankmanChangeRoleAction", 
    "TankmanDismiss", 
    "TankmanDismissAction", 
    "TankmanEquip", 
    "TankmanEquipAction", 
    "TankmanFreeToOwnXpConvertor", 
    "TankmanRecruitAndEquip", 
    "TankmanRestore", 
    "TankmanRestoreAction", 
    "TankmanRetraining", 
    "TankmanRetrainingAction", 
    "TankmanUnload", 
    "TankmanUnloadAction", 
    "TankmenJunkConverter", 
    "TmanAddSkillsAction", 
    "TransferTankmanXP", 
    "TransferTankmanXPAction", 
    "UnlockItemAction", 
    "UnlockItemActionWithResult", 
    "UnlockStats", 
    "UpgradeOptDeviceAction", 
    "UseCrewBookAction", 
    "UseCrewBookProcessor", 
    "UseFreeXpToTankman", 
    "VehicleAutoFillLayoutAction", 
    "VehicleBuyAction", 
    "VehicleRepairAction", 
    "VehicleRepairer", 
    "VehicleSlotBuyer", 
    "Waiting", 
    "ZERO_MONEY", 
    "_UnlockItem", 
    "_logger", 
    "_needExchangeForBuy", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "allEqual", 
    "backport", 
    "canBuyWithGoldExchange", 
    "chain", 
    "decorators", 
    "dependency", 
    "first", 
    "future_async", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "g_techTreeDP", 
    "getDemountKitForOptDevice", 
    "getGUIPrice", 
    "getGunCD", 
    "getInstallerProcessor", 
    "getVehicleShellsLayoutPrice", 
    "listvalues", 
    "logging", 
    "makeSuccess", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "partial", 
    "personal_reserves_dialogs", 
    "pushMessagesFromResult", 
    "shared_events", 
    "showBuyGoldForPersonalReserves", 
    "showBuyGoldForSlot", 
    "showDeconstructionDeviceDialog", 
    "showDeconstructionMultDeviceDialog", 
    "showInventoryMsg", 
    "showMessage", 
    "showShopMsg", 
    "showUnlockMsg", 
    "tryToLoadDefaultShellsLayout", 
    "typing", 
    "unlock", 
    "utilsCanBuyBooster", 
    "vehicles", 
    "viewitems"
  ]
}

### gui.shared.gui_items.items_actions.actions.AccountSettings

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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings", 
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

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canActivate", 
    "canReplace", 
    "doAction", 
    "goodiesCache", 
    "isPremium", 
    "isReplacement", 
    "isUpgrade"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canActivate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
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

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canReplace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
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

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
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

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isPremium

- Kind: method
- Signature: (self, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isReplacement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isUpgrade

- Kind: method
- Signature: (self, newBooster, currentBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newBooster", 
      "currentBooster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AmmunitionBuyAndInstall__confirmOnlyExchange", 
    "_AmmunitionBuyAndInstall__itemsCache", 
    "_changedItems", 
    "_confirm", 
    "_vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall", 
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

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_action", 
    "_confirm", 
    "_showResult", 
    "doAction", 
    "isAsync"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction", 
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

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction", 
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

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._showResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction", 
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

### gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AutoFillVehicleLayoutProcessor__getConsumablesRaw", 
    "_AutoFillVehicleLayoutProcessor__getPrice", 
    "_AutoFillVehicleLayoutProcessor__getShellsRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getConsumablesRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getShellsRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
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
    "first_line": 1705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor", 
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
    "first_line": 1683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BUY_AND_ACTIVATE_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.gui_items.items_actions.actions.BoosterActivator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BoosterActivator._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterActivator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BoosterActivator._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterActivator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BoosterActivator._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterActivator", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BoosterBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BoosterBuyer._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterBuyer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BoosterBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BoosterBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BoosterBuyer", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/goodies.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_mayObtainForMoney", 
    "_mayObtainWithMoneyExchange", 
    "tradeIn"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainForMoney

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyAndActivateBooster__checkBoosterCount", 
    "canBuyBooster", 
    "doAction", 
    "goodiesCache", 
    "handleGoldPurchase", 
    "waitForClientUpdate"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.ActivateBoosterAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster._BuyAndActivateBooster__checkBoosterCount

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.canBuyBooster

- Kind: method
- Signature: (self, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.handleGoldPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.waitForClientUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BuyAndInstallBattleBoostersProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor", 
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
    "first_line": 1644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor", 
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
    "first_line": 1636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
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
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor", 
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
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buyAndInstallItemProcessorCls", 
    "buyAndInstallItem", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.InstallItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.buyAndInstallItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BuyAndInstallItemProcessor__getAdditionalMessages", 
    "_BuyAndInstallItemProcessor__makeConflictMsg", 
    "_formApplyMessage", 
    "_getItemConfirmationData", 
    "_installConfirmatorPluginCls", 
    "_request", 
    "_response", 
    "_storeConfirmatorPluginCls", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleBuyer"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg

- Kind: method
- Signature: (self, conflictedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conflictedText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._formApplyMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._getItemConfirmationData

- Kind: method
- Signature: (self, conflictMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conflictMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyAndInstallShells__confirmOnlyExchange", 
    "_BuyAndInstallShells__itemsCache", 
    "_BuyAndInstallShells__price", 
    "_BuyAndInstallShells__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShells", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShells", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BuyAndInstallShellsProcessor__getShellsRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._BuyAndInstallShellsProcessor__getShellsRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor", 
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
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor", 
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
    "first_line": 1585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_SELL_KEY", 
    "_getItemToBeReplaced", 
    "doAction", 
    "sellModule"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction._getItemToBeReplaced

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.sellModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BuyBattleAbilities__skillIDs", 
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilities._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilities", 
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

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BuyBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_request", 
    "_requestChain"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._requestChain

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.BuyBerthsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyBerthsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBerthsAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyBoosterAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyBoosterAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBoosterAction", 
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

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BuyModuleMeta__getMaxCount", 
    "_BuyModuleMeta__onStatsChanged", 
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__getMaxCount

- Kind: method
- Signature: (self, module, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "module", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__onStatsChanged

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActionVO

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActualPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultPrices

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultValue

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getMaxAvailableItemsCount

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyModuleMeta.submit

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyModuleMeta", 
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

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyVehicleSlotAction__DEFAULT_FLOW", 
    "_BuyVehicleSlotAction__NO_ENOUGH_CREDITS_FLOW", 
    "_BuyVehicleSlotAction__NO_ENOUGH_GOLD_FLOW", 
    "_BuyVehicleSlotAction__checkMoney", 
    "_BuyVehicleSlotAction__itemsCache", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction._BuyVehicleSlotAction__checkMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction", 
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

### gui.shared.gui_items.items_actions.actions.CachedItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChangeSetupEquipmentsIndex__groupID", 
    "_ChangeSetupEquipmentsIndex__layoutIdx", 
    "_ChangeSetupEquipmentsIndex__vehicle", 
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex", 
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

### gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction", 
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

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChangeVehicleSetupEquipments__groupID", 
    "_ChangeVehicleSetupEquipments__layoutIdx", 
    "_request", 
    "_skipRentalIsOver"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._skipRentalIsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction", 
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

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction", 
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

### gui.shared.gui_items.items_actions.actions.Currency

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

### gui.shared.gui_items.items_actions.actions.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Currency", 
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

### gui.shared.gui_items.items_actions.actions.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Currency", 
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

### gui.shared.gui_items.items_actions.actions.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Currency", 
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

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DeconstructMultOptDevice__sortItemsKey", 
    "_action", 
    "_confirm", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._DeconstructMultOptDevice__sortItemsKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice", 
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

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice", 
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

### gui.shared.gui_items.items_actions.actions.DeconstructOptDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DeconstructOptDevice__itemsCache", 
    "_action", 
    "_confirm", 
    "_showResult"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructOptDevice", 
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

### gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructOptDevice", 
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

### gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._showResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructOptDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DiscardPairsProcessor__modIDs", 
    "_DiscardPairsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DiscardPostProgressionPairs__modIDs", 
    "_DiscardPostProgressionPairs__stepIDs", 
    "_DiscardPostProgressionPairs__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs", 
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

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs", 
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

### gui.shared.gui_items.items_actions.actions.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.items_actions.actions.EXT_MONEY_ZERO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.CommonModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ExchangeCreditsSingleItemMeta__checkInventory", 
    "_getSubmitterType", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeXpMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ExchangeXpMeta__checkUnlocks", 
    "_ExchangeXpMeta__exchangeRatesProvider", 
    "_getSubmitterType", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
  ]
}

### gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeXpMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeXpMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ExchangeXpMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeXpMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction", 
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

### gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FrontlineInstallReserves__applyForAllOfType", 
    "_FrontlineInstallReserves__skillsInteractor", 
    "_FrontlineInstallReserves__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves", 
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

### gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves", 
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

### gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "errCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.GUI_ITEM_TYPE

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

### gui.shared.gui_items.items_actions.actions.GroupedItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_groupID", 
    "_groupSize", 
    "_pushGroupedMessages"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.GroupedItemAction._pushGroupedMessages

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.GroupedItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rateType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

### gui.shared.gui_items.items_actions.actions.IGUIItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_IGUIItemAction__skipConfirm", 
    "doAction", 
    "isAsync", 
    "skipConfirm"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.IGUIItemAction.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGUIItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGUIItemAction.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGUIItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGUIItemAction.skipConfirm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IGuiLoader"
}

### gui.shared.gui_items.items_actions.actions.IItemsCache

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

### gui.shared.gui_items.items_actions.actions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache"
}

### gui.shared.gui_items.items_actions.actions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache", 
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

### gui.shared.gui_items.items_actions.actions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache", 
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

### gui.shared.gui_items.items_actions.actions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache"
}

### gui.shared.gui_items.items_actions.actions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache", 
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

### gui.shared.gui_items.items_actions.actions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache", 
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

### gui.shared.gui_items.items_actions.actions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IItemsCache"
}

### gui.shared.gui_items.items_actions.actions.ITradeInController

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

### gui.shared.gui_items.items_actions.actions.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ITradeInController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController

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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController", 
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

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_InstallBattleAbilities__classVehs", 
    "_InstallBattleAbilities__setupItems", 
    "_InstallBattleAbilities__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilities", 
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

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilities", 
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

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_InstallBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_InstallBattleAbilitiesProcessor__getCurrentSkills", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor", 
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
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor", 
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
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "doAction", 
    "installItem"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.InstallItemAction.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.InstallItemAction.installItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallItemAction", 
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

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemDeconstructSpec(typeIdx, intCD, vehicleCD)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "intCD", 
    "typeIdx", 
    "vehicleCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemDeconstructSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemDeconstructSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec"
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.typeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec"
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec"
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_count", 
    "_getMsgCtx", 
    "_getOpPrice", 
    "_getOperation", 
    "_getSuccessMsgType"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getSuccessMsgType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ItemSellSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemSellSpec(typeIdx, intCD, count)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "intCD", 
    "typeIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemSellSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemSellSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec", 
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

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.typeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

### gui.shared.gui_items.items_actions.actions.LOG_ERROR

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

### gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
  ]
}

### gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MAX_ITEMS_FOR_OPERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.items_actions.actions.ModuleBuyAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ModuleBuyAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleBuyAction", 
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

### gui.shared.gui_items.items_actions.actions.ModuleDeconstruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleSeller"
  ]
}

### gui.shared.gui_items.items_actions.actions.ModuleDeconstruct._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleDeconstruct", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.ModuleSeller._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleSeller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleSeller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Money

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

### gui.shared.gui_items.items_actions.actions.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money"
}

### gui.shared.gui_items.items_actions.actions.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Money", 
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

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MultItemsDeconstructionProcessorMessage__items", 
    "_getMsgCtx", 
    "_getOpPrice", 
    "_getOperation", 
    "getNames"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage"
  ]
}

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOpPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/messages/items_processor_messages.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.NATION_CHANGE_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.items_actions.actions.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.items_actions.actions.OptDeviceInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleInstallProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDeviceInstaller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDeviceInstaller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDeviceInstaller", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDeviceInstaller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDevicesInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDevicesInstaller", 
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
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDevicesInstaller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDevicesInstaller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.OptDevicesInstaller", 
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
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchasePairProcessor__discardMod", 
    "_PurchasePairProcessor__modID", 
    "_PurchasePairProcessor__stepID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PurchasePostProgressionPair__modificationID", 
    "_PurchasePostProgressionPair__stepID", 
    "_PurchasePostProgressionPair__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair", 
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

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair", 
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

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PurchasePostProgressionSteps__stepIDs", 
    "_PurchasePostProgressionSteps__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps", 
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

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps", 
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

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseStepsProcessor__getPrice", 
    "_PurchaseStepsProcessor__price", 
    "_PurchaseStepsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseVehSkillTreeSteps__exchangeRatesProvider", 
    "_PurchaseVehSkillTreeSteps__formatValue", 
    "_PurchaseVehSkillTreeSteps__getXPShortage", 
    "_PurchaseVehSkillTreeSteps__itemsCache", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__formatValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__getXPShortage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps", 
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

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps", 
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

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseVehSkillTreeStepsProcessor__getPrice", 
    "_PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText", 
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanEquip"
  ]
}

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.TankmanEquipAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA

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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA", 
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

### gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RemoveOptionalDevice__destroy", 
    "_RemoveOptionalDevice__device", 
    "_RemoveOptionalDevice__everywhere", 
    "_RemoveOptionalDevice__forFitting", 
    "_RemoveOptionalDevice__goodiesCache", 
    "_RemoveOptionalDevice__removeProcessor", 
    "_RemoveOptionalDevice__slotID", 
    "_RemoveOptionalDevice__vehicle", 
    "_RemoveOptionalDevice__wotPlusController", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice", 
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

### gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice", 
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

### gui.shared.gui_items.items_actions.actions.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestCriteria"
}

### gui.shared.gui_items.items_actions.actions.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.RequestState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RequestState__states", 
    "inProcess", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.RequestState.inProcess

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.RequestState.received

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.RequestState.sent

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ResetAllTankmenSkills__PREFIX", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction", 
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

### gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
  ]
}

### gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES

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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES", 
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

### gui.shared.gui_items.items_actions.actions.SellItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.SellItemAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SellItemAction", 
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

### gui.shared.gui_items.items_actions.actions.SellMultipleItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_itemsCache", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.SellMultipleItems.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SellMultipleItems", 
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

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetEquipmentSlotType__slotID", 
    "_SetEquipmentSlotType__uiLoader", 
    "_SetEquipmentSlotType__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType", 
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

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType", 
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

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetEquipmentSlotTypeProcessor__isChange", 
    "_SetEquipmentSlotTypeProcessor__slotID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SoftException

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

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailability__enabled", 
    "_SwitchPrebattleAmmoPanelAvailability__groupID", 
    "_SwitchPrebattleAmmoPanelAvailability__vehName", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailabilityAction__enabled", 
    "_SwitchPrebattleAmmoPanelAvailabilityAction__groupID", 
    "_SwitchPrebattleAmmoPanelAvailabilityAction__vehicle", 
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TankmanAddSkills__getSysMsgKey", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._TankmanAddSkills__getSysMsgKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FREE_INDEX", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanChangePassport

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TankmanChangePassport__hasUniqueData", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassport._TankmanChangePassport__hasUniqueData

- Kind: method
- Signature: (cls, tankman, firstNameID, lastNameID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangePassport", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "tankman", 
      "firstNameID", 
      "lastNameID", 
      "iconID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassport._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangePassport", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassport._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangePassport", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassport._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangePassport", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanChangeRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanChangeRole._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangeRole", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanDismiss

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "restore"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanDismissAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanDismissAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismissAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanEquip._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanEquip", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanEquip", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanEquipAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanEquipAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanEquipAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TankmanRecruitAndEquip__getSysMsgPrefix", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRestore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanRestore._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRestore", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRestore._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRestore", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRestoreAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanRestoreAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRestoreAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanRetraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TankmanRetraining__sysMessagePrefix", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._TankmanRetraining__sysMessagePrefix

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmanUnload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TankmanUnload__sysMsgPrefix", 
    "_TankmanUnload__tmanQuantity", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__sysMsgPrefix

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__tmanQuantity

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnload", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanUnload._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnload", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanUnload._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnload", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmanUnloadAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmanUnloadAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnloadAction", 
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

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction", 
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

### gui.shared.gui_items.items_actions.actions.TransferTankmanXP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor", 
    "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
  ]
}

### gui.shared.gui_items.items_actions.actions.TransferTankmanXP._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TransferTankmanXP", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TransferTankmanXP._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TransferTankmanXP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TransferTankmanXP._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TransferTankmanXP", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/tankman.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction", 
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

### gui.shared.gui_items.items_actions.actions.UnlockItemAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UnlockItemAction__doUnlockItem", 
    "_UnlockItemAction__unlockItem", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

### gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__doUnlockItem

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction", 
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

### gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__unlockItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UnlockItemAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction", 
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

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_UnlockItemActionWithResult__unlockAsyncItem", 
    "doAsyncAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult", 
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

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult.doAsyncAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult", 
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

### gui.shared.gui_items.items_actions.actions.UnlockStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.shared.gui_items.items_actions.actions.UnlockStats.getVehTotalXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UnlockStats.getVehXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UnlockStats.isUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UpgradeOptDeviceAction__itemsCache", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction", 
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

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction", 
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

### gui.shared.gui_items.items_actions.actions.UseCrewBookAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.UseCrewBookAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookAction", 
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

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_makeSuccessData", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._makeSuccessData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_pushGroupedMessages", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman._pushGroupedMessages

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 1301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman", 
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

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_showResult", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction._showResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction", 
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

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_mayObtainForMoney", 
    "_mayObtainWithMoneyExchange", 
    "_showVehicleBuyDialog", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainForMoney

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._showVehicleBuyDialog

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction", 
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

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairAction", 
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

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairAction", 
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

### gui.shared.gui_items.items_actions.actions.VehicleRepairer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.items_actions.actions.VehicleRepairer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairer", 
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
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleRepairer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleRepairer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairer", 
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
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer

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

### gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer", 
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

### gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer", 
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

### gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer", 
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

### gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer", 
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

### gui.shared.gui_items.items_actions.actions.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_UnlockItem__clear", 
    "_UnlockItem__getCostCtx", 
    "_UnlockItem__onBlueprintsModeChanged", 
    "_createPlugins", 
    "_isEnoughXpToUnlock", 
    "_itemConfirmatorCls", 
    "_itemValidatorCls", 
    "_showResult"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__getCostCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__onBlueprintsModeChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._isEnoughXpToUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._UnlockItem._showResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.items_actions.actions._UnlockItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions._logger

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

### gui.shared.gui_items.items_actions.actions._needExchangeForBuy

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

### gui.shared.gui_items.items_actions.actions.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.allEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "accessor"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "price", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.items_actions.actions.first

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

### gui.shared.gui_items.items_actions.actions.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.shared.gui_items.items_actions.actions.g_playerEvents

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

### gui.shared.gui_items.items_actions.actions.getDemountKitForOptDevice

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/demount_kit.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.getGUIPrice

- Kind: function
- Signature: (item, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/economics.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.getGunCD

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

### gui.shared.gui_items.items_actions.actions.getInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "vehicle", 
      "newComponentItem", 
      "slotIdx", 
      "install", 
      "isUseMoney", 
      "conflictedEqs", 
      "skipConfirm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "True", 
      "False", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.getVehicleShellsLayoutPrice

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

### gui.shared.gui_items.items_actions.actions.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.namedtuple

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

### gui.shared.gui_items.items_actions.actions.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.partial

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

### gui.shared.gui_items.items_actions.actions.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resultMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.showBuyGoldForPersonalReserves

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.showBuyGoldForSlot

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fullPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.showDeconstructionDeviceDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.showDeconstructionMultDeviceDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.showInventoryMsg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msg", 
      "item", 
      "msgType"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.showMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "scopeMsg", 
      "msg", 
      "item", 
      "msgType"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.showShopMsg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msg", 
      "item", 
      "msgType"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.showUnlockMsg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msg", 
      "item", 
      "msgType"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "<default:enumerations.EnumItem>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.tryToLoadDefaultShellsLayout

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.items_actions.actions.utilsCanBuyBooster

- Kind: function
- Signature: (booster, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "booster", 
      "itemsCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.items_actions.actions.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canActivate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canReplace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isPremium (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isReplacement (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isUpgrade (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.isAsync (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getConsumablesRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getShellsRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterActivator._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator — INHERITS → gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BoosterBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer — INHERITS → gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster._BuyAndActivateBooster__checkBoosterCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.canBuyBooster (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.handleGoldPurchase (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.waitForClientUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster — INHERITS → gui.shared.gui_items.items_actions.actions.ActivateBoosterAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters — INHERITS → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables — INHERITS → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.buyAndInstallItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.InstallItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._formApplyMessage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._getItemConfirmationData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices — INHERITS → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._BuyAndInstallShellsProcessor__getShellsRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction._getItemToBeReplaced (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.sellModule (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._requestChain (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilities — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyBattleAbilities._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilities — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBerthsAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyBerthsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBerthsAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBoosterAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyBoosterAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBoosterAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__getMaxCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__onStatsChanged (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActionVO (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActualPrices (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyModuleMeta.submit (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction._BuyVehicleSlotAction__checkMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.CachedItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Currency — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._DeconstructMultOptDevice__sortItemsKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor — INHERITS → gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ExchangeXpMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.GroupedItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.GroupedItemAction._pushGroupedMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GroupedItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGUIItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGUIItemAction.isAsync (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGUIItemAction.skipConfirm (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGuiLoader.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IGuiLoader.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.formatters (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.scale (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.tutorial (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.InstallItemAction.installItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._asdict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._make (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.intCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.typeIdx (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemSellSpec._asdict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemSellSpec._make (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ItemSellSpec._replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemSellSpec.count (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemSellSpec.intCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.ItemSellSpec.typeIdx (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleBuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleBuyAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleBuyAction — INHERITS → gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleDeconstruct — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleDeconstruct._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleDeconstruct — INHERITS → gui.shared.gui_items.processors.module.ModuleSeller (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleSeller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller — INHERITS → gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.get (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.items (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage.getNames (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage — INHERITS → gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller — INHERITS → gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__formatValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__getXPShortage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction — INHERITS → gui.shared.gui_items.items_actions.actions.TankmanEquipAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip — INHERITS → gui.shared.gui_items.processors.tankman.TankmanEquip (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RequestCriteria — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestCriteria.getConditions (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria — DECLARES_PROPERTY → gui.shared.gui_items.items_actions.actions.RequestCriteria.conditions (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RequestState — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestState.inProcess (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestState.received (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RequestState.sent (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SellItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SellItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SellItemAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SellMultipleItems — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SellMultipleItems.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SellMultipleItems — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanAddSkills._TankmanAddSkills__getSysMsgKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanAddSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanAddSkills._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanAddSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangePassport._TankmanChangePassport__hasUniqueData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangePassport._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangePassport._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangePassport._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRole — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanChangeRole._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRole — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanDismissAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanDismissAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismissAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanDismiss._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanDismiss._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanDismiss._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanEquipAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquipAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquip — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRestoreAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRestoreAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestoreAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRestore — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRestore._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestore — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRestore._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestore — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRetraining._TankmanRetraining__sysMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRetraining._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanRetraining._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanUnloadAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanUnloadAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnloadAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__sysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__tmanQuantity (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanUnload._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmanUnload._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TransferTankmanXP._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TransferTankmanXP._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.TransferTankmanXP._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP — INHERITS → gui.shared.gui_items.Tankman.BaseBookConvertingFormatter (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult.doAsyncAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult — INHERITS → gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__doUnlockItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__unlockItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction — INHERITS → gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockStats — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockStats.getVehXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseCrewBookAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseCrewBookAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookAction — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor — INHERITS → gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman._pushGroupedMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman — INHERITS → gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleBuyAction._showVehicleBuyDialog (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleBuyAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction — INHERITS → gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleRepairAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleRepairAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleRepairer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleRepairer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleRepairer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__clear (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__getCostCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__onBlueprintsModeChanged (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._createPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._isEnoughXpToUnlock (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — DECLARES_METHOD → gui.shared.gui_items.items_actions.actions._UnlockItem._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem — INHERITS → gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.unlock (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.impl.lobby.personal_reserves.personal_reserves_dialogs (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:30Z | runtime_introspection | Read-only REPL inventory: 698 symbols and 680 relationships.
