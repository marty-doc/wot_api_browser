# gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup runtime API

- Module: gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:46Z
- Symbols: 453
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Currency", 
    "DIALOGS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITradeInController", 
    "RES_ICONS", 
    "SortableDAAPIDataProvider", 
    "TradeInPopup", 
    "TradeInPopupMeta", 
    "Vehicle", 
    "_INACCESSIBLE_FOR_TRADE_STATES", 
    "_TradeInDataProvider", 
    "absolute_import", 
    "dependency", 
    "makeTooltip", 
    "makeVehicleBasicVO", 
    "packHeaderColumnData", 
    "packItemActionTooltipData", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1122, 
  "attribute_names": [
    "ACCOUNTCOMPLETION_ACCOUNTALREADYHASEMAIL", 
    "ACCOUNTCOMPLETION_ACTIVATE_BUTTON", 
    "ACCOUNTCOMPLETION_ACTIVATE_COUNTDOWNTEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_ENTERCREDENTIALSAGAIN", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYDIED", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYERROR", 
    "ACCOUNTCOMPLETION_ACTIVATE_MISSPELL", 
    "ACCOUNTCOMPLETION_ACTIVATE_TEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_TITLE", 
    "ACCOUNTCOMPLETION_ACTIVATE_TOOMANYINCORRECTTRIES", 
    "ACCOUNTCOMPLETION_ADD", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_SUBTITLE", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_TITLE", 
    "ACCOUNTCOMPLETION_CANCEL", 
    "ACCOUNTCOMPLETION_EMAILALREADYTAKEN", 
    "ACCOUNTCOMPLETION_EMAILFORBIDDEN", 
    "ACCOUNTCOMPLETION_EMAILISTOOLONG", 
    "ACCOUNTCOMPLETION_EMAILISTOOSHORT", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_TITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ERROR_CODEALREADYSENT", 
    "ACCOUNTCOMPLETION_EMAILPROVIDERBANNED", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRY", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRYHEADER", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDNAME", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDPLACEHOLDER", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLE", 
    "ACCOUNTCOMPLETION_ERRORISWRONG", 
    "ACCOUNTCOMPLETION_LATER", 
    "ACCOUNTCOMPLETION_REWARDSTITLE", 
    "ACCOUNTCOMPLETION_SUBMIT", 
    "ACCOUNTCOMPLETION_WAITING_QUEUE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLETIMED", 
    "ALL_ENUM", 
    "BARRACKSEXPANDNOTENOUGHMONEY_CANCEL", 
    "BARRACKSEXPANDNOTENOUGHMONEY_MESSAGE", 
    "BARRACKSEXPANDNOTENOUGHMONEY_SUBMIT", 
    "BARRACKSEXPANDNOTENOUGHMONEY_TITLE", 
    "BARRACKSEXPAND_CANCEL", 
    "BARRACKSEXPAND_MESSAGE", 
    "BARRACKSEXPAND_SUBMIT", 
    "BARRACKSEXPAND_TITLE", 
    "BATTLEROYALE_PREBATTLE_CANCEL", 
    "BATTLEROYALE_PREBATTLE_MESSAGE", 
    "BATTLEROYALE_PREBATTLE_SUBMIT", 
    "BATTLEROYALE_PREBATTLE_TITLE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_TITLE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_TITLE", 
    "BUYCONFIRMATION_CANCEL", 
    "BUYCONFIRMATION_MESSAGE", 
    "BUYCONFIRMATION_MESSAGECOMBINE", 
    "BUYCONFIRMATION_STRINGEQUIPMENT_SUBMIT", 
    "BUYCONFIRMATION_SUBMIT", 
    "BUYCONFIRMATION_TITLE", 
    "BUYINSTALLCONFIRMATION_CANCEL", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_HIGHLIGHTENTEXT", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_POSTFIX", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_PREFIX", 
    "BUYINSTALLCONFIRMATION_MESSAGE", 
    "BUYINSTALLCONFIRMATION_MESSAGECOMBINE", 
    "BUYINSTALLCONFIRMATION_SUBMIT", 
    "BUYINSTALLCONFIRMATION_TITLE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_CANCEL", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_MESSAGE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_SUBMIT", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_TITLE", 
    "BUYSLOTCONFIRMATION_CANCEL", 
    "BUYSLOTCONFIRMATION_MESSAGE", 
    "BUYSLOTCONFIRMATION_SUBMIT", 
    "BUYSLOTCONFIRMATION_TITLE", 
    "BUYSLOTNOTENOUGH_CREDITS_CANCEL", 
    "BUYSLOTNOTENOUGH_CREDITS_MESSAGE", 
    "BUYSLOTNOTENOUGH_CREDITS_SUBMIT", 
    "BUYSLOTNOTENOUGH_CREDITS_TITLE", 
    "BUYSLOTNOTENOUGH_GOLD_CANCEL", 
    "BUYSLOTNOTENOUGH_GOLD_MESSAGE", 
    "BUYSLOTNOTENOUGH_GOLD_SUBMIT", 
    "BUYSLOTNOTENOUGH_GOLD_TITLE", 
    "BUYSLOTSHOPCONFIRMATION_CANCEL", 
    "BUYSLOTSHOPCONFIRMATION_MESSAGECOMBINE", 
    "BUYSLOTSHOPCONFIRMATION_SUBMIT", 
    "BUYSLOTSHOPCONFIRMATION_TITLE", 
    "BUYSLOT_HANGARSLOT_HEADER", 
    "BUYVEHICLEWINDOW_AMMOCHECKBOX", 
    "BUYVEHICLEWINDOW_CANCELBTN", 
    "BUYVEHICLEWINDOW_CREWINVEHICLE", 
    "BUYVEHICLEWINDOW_FREERENTSLOT", 
    "BUYVEHICLEWINDOW_FULLAMMO", 
    "BUYVEHICLEWINDOW_NOTEMPTYAMMO", 
    "BUYVEHICLEWINDOW_PRICELABEL", 
    "BUYVEHICLEWINDOW_SLOTCHECKBOX", 
    "BUYVEHICLEWINDOW_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TABS_BUY", 
    "BUYVEHICLEWINDOW_TABS_TRADE", 
    "BUYVEHICLEWINDOW_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TANKMENLABEL", 
    "BUYVEHICLEWINDOW_TANKMENTOTALLABEL", 
    "BUYVEHICLEWINDOW_TITLE", 
    "BUYVEHICLEWINDOW_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_CANCELBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_ERRORMESSAGE", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_QUESTION", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_NOVEHICLES", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_SAVING", 
    "BUYVEHICLEWINDOW_TRADEIN_PRICELABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_STUDYLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TRADEIN_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_VEHICLE_CHOOSE", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING_CHOOSE", 
    "BUYVEHICLEWINDOW_WARNING", 
    "CHALLENGE_MISSIONS_ACTIVATION_CANCEL", 
    "CHALLENGE_MISSIONS_ACTIVATION_CONFIRM", 
    "CHALLENGE_MISSIONS_ACTIVATION_DESCRIPTION", 
    "CHALLENGE_MISSIONS_ACTIVATION_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_CANCEL", 
    "CHALLENGE_MISSIONS_RESTART_CONFIRM", 
    "CHALLENGE_MISSIONS_RESTART_DESCRIPTION", 
    "CHALLENGE_MISSIONS_RESTART_FREE_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_PAID_TITLE", 
    "CHALLENGE_MISSIONS_SURRENDER_CANCEL", 
    "CHALLENGE_MISSIONS_SURRENDER_CONFIRM", 
    "CHALLENGE_MISSIONS_SURRENDER_DESCRIPTION", 
    "CHALLENGE_MISSIONS_SURRENDER_TITLE", 
    "CHANGEGRAPHICS_CANCEL", 
    "CHANGEGRAPHICS_MESSAGE", 
    "CHANGEGRAPHICS_SUBMIT", 
    "CHANGEGRAPHICS_TITLE", 
    "CHANGEPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEPERIPHERY_CANCEL", 
    "CHANGEPERIPHERY_MESSAGE", 
    "CHANGEPERIPHERY_SUBMIT", 
    "CHANGEPERIPHERY_TITLE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEROAMINGPERIPHERY_CANCEL", 
    "CHANGEROAMINGPERIPHERY_MESSAGE", 
    "CHANGEROAMINGPERIPHERY_SUBMIT", 
    "CHANGEROAMINGPERIPHERY_TITLE", 
    "CLANCONFIRMJOINING_CANCEL", 
    "CLANCONFIRMJOINING_MESSAGE", 
    "CLANCONFIRMJOINING_MESSAGE_CLANEXIT", 
    "CLANCONFIRMJOINING_MESSAGE_CLANNAME", 
    "CLANCONFIRMJOINING_SUBMIT", 
    "CLANCONFIRMJOINING_TITLE", 
    "CLAN_DATA_NOT_AVAILABLE_CANCEL", 
    "CLAN_DATA_NOT_AVAILABLE_MESSAGE", 
    "CLAN_DATA_NOT_AVAILABLE_TITLE", 
    "COMMON_CANCEL", 
    "COMMON_CONFIRM_CANCEL", 
    "COMMON_CONFIRM_SUBMIT", 
    "COMMON_COST", 
    "COMMON_ERROR_CANCEL", 
    "COMMON_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALL_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALL_TITLE", 
    "CONFIRMBUYANDINSTALL_CANCEL", 
    "CONFIRMBUYANDINSTALL_DEPOTMESSAGE", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_AMOUNT", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_BODY", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDS

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TradeInPopup__fillDP", 
    "_TradeInPopup__initControls", 
    "_TradeInPopup__onResync", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "onSelectVehicle", 
    "onWindowClose", 
    "tradeIn"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__fillDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__initControls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__onResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onSelectVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "onSelectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TradeInPopupMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TradeInPopupMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.onSelectVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TradeInPopupMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TradeInDataProvider__makeVO", 
    "_TradeInDataProvider__rebuildMapping", 
    "_getItemPriceActionData", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedIdx", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__makeVO

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__rebuildMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._getItemPriceActionData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.buildList

- Kind: method
- Signature: (self, changedVehsCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changedVehsCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.setSelectedID

- Kind: method
- Signature: (self, selId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.makeVehicleBasicVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "levelsRange", 
      "vehicleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/vo_converters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.packHeaderColumnData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "columnID", 
      "btnWidth", 
      "btnHeight", 
      "label", 
      "icon", 
      "tooltip", 
      "direction", 
      "showSeparator", 
      "textAlign", 
      "enabled", 
      "verticalTextAlign"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "descending", 
      "True", 
      "center", 
      "False", 
      "bottom"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/formatters.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.packItemActionTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "isBuying"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/formatters.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.viewitems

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

- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__fillDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__onResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup — INHERITS → gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__rebuildMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._getItemPriceActionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:46Z | runtime_introspection | Read-only REPL inventory: 453 symbols and 448 relationships.
