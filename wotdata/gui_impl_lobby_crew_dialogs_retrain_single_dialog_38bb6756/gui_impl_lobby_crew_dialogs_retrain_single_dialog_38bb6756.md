# gui.impl.lobby.crew.dialogs.retrain_single_dialog runtime API

- Module: gui.impl.lobby.crew.dialogs.retrain_single_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:35Z
- Symbols: 604
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.retrain_single_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "Any", 
    "BaseCrewDialogTemplateView", 
    "BigWorld", 
    "ButtonType", 
    "CancelButton", 
    "ConfirmButton", 
    "DefaultDialogPlaceHolders", 
    "DialogButtons", 
    "DisableState", 
    "IAppLoader", 
    "IItemsCache", 
    "ItemPrice", 
    "MoneyBalance", 
    "MoneyForPurchase", 
    "NO_SLOT", 
    "Optional", 
    "R", 
    "RetrainRoleModel", 
    "RetrainSingleDialog", 
    "RetrainSingleDialogModel", 
    "RetrainSinglePriceList", 
    "SOUNDS", 
    "SoundGroups", 
    "TOOLTIPS_CONSTANTS", 
    "Tankman", 
    "TankmanDescr", 
    "TooltipConstants", 
    "VEHICLE_TAGS", 
    "Vehicle", 
    "_LOC", 
    "dependency", 
    "event_dispatcher", 
    "factory", 
    "fillVehicleInfo", 
    "getPurchaseGoldForCredits", 
    "getPurchaseMoneyState", 
    "ifWGMAvailableButtonUpdate", 
    "packBaseTankman", 
    "packSkills", 
    "showBuyGoldForCrew"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_isClosed"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GHOST", 
    "MAIN", 
    "PRIMARY", 
    "PRIMARY_GREEN", 
    "PRIMARY_RED", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.DisableState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLE", 
    "CREWLOCK", 
    "FORCED", 
    "FREEOPERATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader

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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache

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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._initTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyForPurchase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENOUGH", 
    "ENOUGH_WITH_EXCHANGE", 
    "NOT_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getIsTaken", 
    "getRolesCount", 
    "setIconName", 
    "setIsTaken", 
    "setRolesCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getIsTaken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getRolesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setIsTaken

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setRolesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_RetrainSingleDialog__countSlotsForRole", 
    "_RetrainSingleDialog__getSlotByVehicleRole", 
    "_RetrainSingleDialog__getTankmanWithTargetRole", 
    "_RetrainSingleDialog__hasIrrelevantPerk", 
    "_RetrainSingleDialog__isRoleChanging", 
    "_RetrainSingleDialog__isRoleTaken", 
    "_RetrainSingleDialog__isVehicleReady", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_beforeActions", 
    "_getCallbacks", 
    "_getEvents", 
    "_getRoleChangeDisableState", 
    "_getWarning", 
    "_initModel", 
    "_isChangeRoleVisible", 
    "_isRoleChangeForced", 
    "_itemsCache", 
    "_lastChangeRoleChecked", 
    "_nativeTankmanRoles", 
    "_onConsumeWalletUpdate", 
    "_onLoading", 
    "_onPriceChange", 
    "_onRoleChanged", 
    "_onRoleSelected", 
    "_onVehiclesInventoryUpdate", 
    "_originalTargetSlotIdx", 
    "_priceListContent", 
    "_retrainTankmen", 
    "_roles", 
    "_setResult", 
    "_tankman", 
    "_targetRole", 
    "_targetSlotIdx", 
    "_toolTipMgr", 
    "_updateRoles", 
    "_updateTankmanAfter", 
    "_vehicle", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__countSlotsForRole

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__getSlotByVehicleRole

- Kind: method
- Signature: (requestRole, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__getTankmanWithTargetRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__hasIrrelevantPerk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isRoleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isRoleTaken

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isVehicleReady

- Kind: method
- Signature: (veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getRoleChangeDisableState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._initModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onConsumeWalletUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onPriceChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onRoleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onRoleSelected

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onVehiclesInventoryUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._retrainTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._updateRoles

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._updateTankmanAfter

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getHasRetrainDiscount", 
    "getIsPriceSelected", 
    "getRoleChangeType", 
    "getTargetVehicleType", 
    "getTitle", 
    "getWarning", 
    "onRoleCheckChanged", 
    "onRoleSelected", 
    "roleChange", 
    "setHasRetrainDiscount", 
    "setIsPriceSelected", 
    "setTitle", 
    "setWarning", 
    "targetVehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.dialogs.tankman_skills_change_base_dialog_model.TankmanSkillsChangeBaseDialogModel"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getHasRetrainDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getIsPriceSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getRoleChangeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getTargetVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.roleChange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setHasRetrainDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setIsPriceSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setWarning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.targetVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_deselectCurrentCard", 
    "_fillPrices", 
    "_getDisableTooltipData", 
    "_getOperationCustomData", 
    "_getOperationData", 
    "_onTankmanChanged", 
    "_priceListPacker", 
    "_tankman", 
    "_targetRole", 
    "_vehicle", 
    "isAllRetrainOperationFree", 
    "isRoleChangeAvailable", 
    "selectedOperationData", 
    "updateTargetRole"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._deselectCurrentCard

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._fillPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getDisableTooltipData

- Kind: method
- Signature: (isDiscount, isUseless, isDisableByRoleChange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getOperationCustomData

- Kind: method
- Signature: (self, tankman, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getOperationData

- Kind: method
- Signature: (self, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._onTankmanChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._priceListPacker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.isAllRetrainOperationFree

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.isRoleChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.selectedOperationData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.updateTargetRole

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman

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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle"
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.getPurchaseGoldForCredits

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.getPurchaseMoneyState

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.ifWGMAvailableButtonUpdate

- Kind: function
- Signature: (vm, itemsCache, button, checkIsPriceSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.packBaseTankman

- Kind: function
- Signature: (vmTankman, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.packSkills

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.dialogs.retrain_single_dialog.showBuyGoldForCrew

- Kind: function
- Signature: (fullPrice)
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

- gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.BaseCrewDialogTemplateView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.DefaultDialogPlaceHolders — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.DisableState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyBalance — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.MoneyForPurchase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getIsTaken (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.getRolesCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setIsTaken (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel.setRolesCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainRoleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getHasRetrainDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getIsPriceSelected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getRoleChangeType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getTargetVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.getWarning (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setHasRetrainDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setIsPriceSelected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.setWarning (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.roleChange (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel.targetVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialogModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.dialogs.tankman_skills_change_base_dialog_model.TankmanSkillsChangeBaseDialogModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__countSlotsForRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__getSlotByVehicleRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__getTankmanWithTargetRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__hasIrrelevantPerk (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isRoleChanging (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isRoleTaken (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._RetrainSingleDialog__isVehicleReady (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getRoleChangeDisableState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._getWarning (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._initModel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onConsumeWalletUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onPriceChange (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onRoleChanged (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onRoleSelected (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._onVehiclesInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._retrainTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._setResult (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._updateRoles (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog._updateTankmanAfter (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSingleDialog — INHERITS → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._deselectCurrentCard (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._fillPrices (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getDisableTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getOperationCustomData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._getOperationData (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._onTankmanChanged (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.updateTargetRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList._priceListPacker (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.isAllRetrainOperationFree (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.isRoleChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList.selectedOperationData (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.RetrainSinglePriceList — INHERITS → gui.impl.lobby.crew.dialogs.price_cards_content.base_price_list.BasePriceList (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr._updateRank (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.addSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.addXP (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getPassport (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.respecialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalXP (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.freeXP (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.gid (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.group (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.isUnique (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.kpi (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.roleID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.crew.dialogs.retrain_single_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:35Z | runtime_introspection | Read-only REPL inventory: 604 symbols and 600 relationships.
