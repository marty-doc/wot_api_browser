# gui.impl.lobby.hangar.presenters.shells_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.shells_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:18Z
- Symbols: 189
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.shells_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BASE_SHELL_PARAMETERS", 
    "BuyPriceModelBuilder", 
    "GUI_ITEM_TYPE", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IWalletController", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "ShellDealPanel", 
    "ShellInteractor", 
    "ShellModel", 
    "ShellProvider", 
    "ShellTabs", 
    "ShellsModel", 
    "ShellsPresenter", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "_MIN_MECHANIC_PRIORITY", 
    "absolute_import", 
    "chain", 
    "createShellMechanicsModels", 
    "createShellMechanicsSubtypesModel", 
    "createShellSpecificationModel", 
    "dependency", 
    "fillViewModelsArray", 
    "first", 
    "g_currentVehicle", 
    "getLobbyStateMachine", 
    "getMechanicParameters", 
    "getShellParameters", 
    "getShellsLoadSize", 
    "sound_helpers", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID", 
      "balance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.GUI_ITEM_TYPE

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

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider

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

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache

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

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController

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

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "skipDialog"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "sectionName", 
      "sectionSwitched"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._swapSlots

- Kind: method
- Signature: (self, leftID, rightID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/shell.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeShell

- Kind: method
- Signature: (self, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeSlotsOrderByIntCD

- Kind: method
- Signature: (self, newShellIntCDsOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newShellIntCDsOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentShellSlotID

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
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

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "swap"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_initialize", 
    "getBuyCount", 
    "getCount", 
    "getDelta", 
    "getInDepotCount", 
    "getIntCD", 
    "getIsMounted", 
    "getIsMountedMoreThanOne", 
    "getItemInstalledSetupIdx", 
    "getItemPriceType", 
    "getItemsCount", 
    "getKind", 
    "getMechanics", 
    "getMechanicsSubtypes", 
    "getMechanicsSubtypesType", 
    "getMechanicsType", 
    "getPriceType", 
    "getPropertiesList", 
    "getPropertiesListType", 
    "getTotalPriceType", 
    "getType", 
    "getValue", 
    "itemPrice", 
    "price", 
    "setBuyCount", 
    "setCount", 
    "setDelta", 
    "setInDepotCount", 
    "setIntCD", 
    "setIsMounted", 
    "setIsMountedMoreThanOne", 
    "setItemInstalledSetupIdx", 
    "setItemsCount", 
    "setKind", 
    "setMechanics", 
    "setMechanicsSubtypes", 
    "setPropertiesList", 
    "setType", 
    "setValue", 
    "totalPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getBuyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getInDepotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMountedMoreThanOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemInstalledSetupIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getTotalPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.itemPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setBuyCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setDelta

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setInDepotCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMounted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMountedMoreThanOne

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemInstalledSetupIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanicsSubtypes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setPropertiesList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shell_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.totalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillSpecification", 
    "_itemsCache", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider._fillSpecification

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "array", 
      "ctx", 
      "itemFilter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "array", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAmmoMaxSize", 
    "getAutoloadEnabled", 
    "getClip", 
    "getHasChanges", 
    "getInstalledCount", 
    "getShells", 
    "getShellsType", 
    "onShellUpdate", 
    "setAmmoMaxSize", 
    "setAutoloadEnabled", 
    "setClip", 
    "setHasChanges", 
    "setInstalledCount", 
    "setShells"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAmmoMaxSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAutoloadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getClip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getHasChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getInstalledCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShellsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAmmoMaxSize

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAutoloadEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setClip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setHasChanges

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setInstalledCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setShells

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/loadout/shells/shells_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ShellsPresenter__createShellItem", 
    "_ShellsPresenter__exchangeRates", 
    "_ShellsPresenter__fillShellItemPriceModel", 
    "_ShellsPresenter__itemsCache", 
    "_ShellsPresenter__onShellUpdate", 
    "_ShellsPresenter__updateShellItem", 
    "_ShellsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getDealPanel", 
    "_getEvents", 
    "_onSlotAction", 
    "_onSwapSlots", 
    "_setHasChanges", 
    "_updateModel", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__createShellItem

- Kind: method
- Signature: (self, shell, installedShell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shell", 
      "installedShell"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Kind: method
- Signature: (self, shellItemPrice, itemPriceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellItemPrice", 
      "itemPriceModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__updateShellItem

- Kind: method
- Signature: (self, shellModels, shellModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellModels", 
      "shellModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._setHasChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "autoloadEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.shells_presenter._MIN_MECHANIC_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.presenters.shells_presenter.chain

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

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellMechanicsModels

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellMechanicItems", 
      "minPriority"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellMechanicsSubtypesModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellMechanicItems", 
      "minPriority"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellSpecificationModel

- Kind: function
- Signature: (paramName, parameters, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "paramName", 
      "parameters", 
      "mechanic"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.first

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

### gui.impl.lobby.hangar.presenters.shells_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.shells_presenter.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.getMechanicParameters

- Kind: function
- Signature: (mechanic, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanic", 
      "parameters"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.getShellParameters

- Kind: function
- Signature: (vehicle, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_mechanics_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.shells_presenter.getShellsLoadSize

- Kind: function
- Signature: (gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 119, 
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

- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getBuyCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getDelta (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getInDepotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMounted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getKind (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesListType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getTotalPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setBuyCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setDelta (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setInDepotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMounted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setKind (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanicsSubtypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setPropertiesList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.itemPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.price (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.totalPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAmmoMaxSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getClip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getInstalledCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShells (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShellsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAmmoMaxSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setClip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setInstalledCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setShells (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel — INHERITS → gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter.isShellState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.shells_presenter — IMPORTS → gui.shared.sound_helpers (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.shells_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.shells_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:18Z | runtime_introspection | Read-only REPL inventory: 189 symbols and 182 relationships.
