# gui.impl.dialogs.sub_views.content.select_option_content runtime API

- Module: gui.impl.dialogs.sub_views.content.select_option_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:19Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.content.select_option_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ComponentType", 
    "Currency", 
    "CurrencySize", 
    "CurrencyType", 
    "DemountKitOption", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "MapOption", 
    "MoneyOption", 
    "R", 
    "SelectDemountKitViewModel", 
    "SelectMapViewModel", 
    "SelectMoneyViewModel", 
    "SelectOptionBaseItemViewModel", 
    "SelectOptionBasePresenter", 
    "SelectOptionContent", 
    "SelectOptionViewModel", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipType", 
    "View", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "createBackportTooltipContent", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCurrencyTooltipAlias", 
    "getDemountKitForOptDevice", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.ComponentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "DEMOUNT_KIT", 
    "MAP", 
    "MONEY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.Currency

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

### gui.impl.dialogs.sub_views.content.select_option_content.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.Currency", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.Currency", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.Currency", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.CurrencySize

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

### gui.impl.dialogs.sub_views.content.select_option_content.CurrencyType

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

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DemountKitOption__demountKit", 
    "_VIEW_MODEL", 
    "_goodiesChangeHandler", 
    "_itemsCache", 
    "_tooltipFactory", 
    "dispose", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption._goodiesChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption._tooltipFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption"
}

### gui.impl.dialogs.sub_views.content.select_option_content.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.GUI_ITEM_TYPE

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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache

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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache"
}

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache"
}

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache"
}

### gui.impl.dialogs.sub_views.content.select_option_content.MapOption

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_updateIcon", 
    "_updateText", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.MapOption._updateIcon

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MapOption", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MapOption._updateText

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MapOption", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MapOption.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MapOption"
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MoneyOption__price", 
    "_VIEW_MODEL", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_tooltipFactory", 
    "_updateIcon", 
    "_updateMoney", 
    "_updateShortage", 
    "dispose", 
    "initialize", 
    "shortage", 
    "updatePrice", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._tooltipFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateShortage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.shortage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption"
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.updatePrice

- Kind: method
- Signature: (self, newPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getStorageCount", 
    "getText", 
    "setStorageCount", 
    "setText"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_demount_kit_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.getStorageCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_demount_kit_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_demount_kit_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.setStorageCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_demount_kit_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_demount_kit_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getText", 
    "setText"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_map_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_map_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_map_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "cost", 
    "getCostType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_money_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel.cost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel.getCostType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_money_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getComponentType", 
    "getIcon", 
    "getIsDisabled", 
    "getTooltipType", 
    "setComponentType", 
    "setIcon", 
    "setIsDisabled", 
    "tooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getComponentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setComponentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_base_item_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SelectOptionBasePresenter__isDisabled", 
    "_SelectOptionBasePresenter__viewModel", 
    "_VIEW_MODEL", 
    "dispose", 
    "initialize", 
    "tooltipFactory", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SelectOptionContent__itemClickHandler", 
    "_SelectOptionContent__presenterList", 
    "_SelectOptionContent__selectedIndex", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "addOption", 
    "createToolTipContent", 
    "onSelectionChanged", 
    "selectedIndex", 
    "setMessage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._SelectOptionContent__itemClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.addOption

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.selectedIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.setMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent"
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getMessage", 
    "getSelectedIndexes", 
    "getSelectedIndexesType", 
    "onClicked", 
    "setItems", 
    "setMessage", 
    "setSelectedIndexes"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getSelectedIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getSelectedIndexesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setSelectedIndexes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.SoftException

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

### gui.impl.dialogs.sub_views.content.select_option_content.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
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

### gui.impl.dialogs.sub_views.content.select_option_content.TooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ABSENT", 
    "BACKPORT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl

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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings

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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings", 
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

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.select_option_content.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "specialAlias", 
      "specialArgs", 
      "isSpecial", 
      "tooltip", 
      "tooltipData", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.g_clientUpdateManager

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

### gui.impl.dialogs.sub_views.content.select_option_content.getCurrencyTooltipAlias

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.select_option_content.getDemountKitForOptDevice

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.content.select_option_content.ComponentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.CurrencySize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.Currency.convertExternal (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption._goodiesChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption._tooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.dispose (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.DemountKitOption — INHERITS → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.Event — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.Event.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.MapOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MapOption._updateIcon (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MapOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MapOption._updateText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MapOption — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.MapOption.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.MapOption — INHERITS → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._tooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateIcon (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateMoney (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption._updateShortage (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.dispose (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.updatePrice (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.shortage (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.MoneyOption — INHERITS → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.getStorageCount (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.getText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.setStorageCount (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel.setText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectDemountKitViewModel — INHERITS → gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel.getText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel.setText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMapViewModel — INHERITS → gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel.getCostType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel.cost (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectMoneyViewModel — INHERITS → gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model.SelectOptionBaseItemViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getComponentType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getIcon (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.getTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setComponentType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setIcon (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel.tooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBaseItemViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.dispose (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._SelectOptionContent__itemClickHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.addOption (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.setMessage (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.selectedIndex (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getItems (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getItemsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getMessage (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getSelectedIndexes (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.getSelectedIndexesType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setItems (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setMessage (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel.setSelectedIndexes (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.TooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.select_option_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.select_option_content — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.content.select_option_content — IMPORTS → gui.Scaleform.framework.entities.View (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.content.select_option_content — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.content.select_option_content — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.content.select_option_content — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:19Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 118 relationships.
