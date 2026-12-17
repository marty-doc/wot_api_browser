# gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:53Z
- Symbols: 436
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "CONFIRM_EXCHANGE_DIALOG_TYPES", 
    "ColorSchemeManager", 
    "Currency", 
    "DIALOGS", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "Event", 
    "ExchangeCreditsForSlotMeta", 
    "ExchangeCreditsMultiItemsMeta", 
    "ExchangeCreditsSingleItemMeta", 
    "ExchangeCreditsSingleItemModalMeta", 
    "ExchangeCreditsWebProductMeta", 
    "ExchangeDiscountType", 
    "ExchangeXpMeta", 
    "GUI_ITEM_TYPE", 
    "GoldToCreditsExchanger", 
    "I18N_EXCHANGENONEEDTEXT_KEY", 
    "I18N_GOLDNOTENOUGHTEXT_KEY", 
    "I18N_NEEDGOLDTEXT_KEY", 
    "I18N_NEEDITEMSSTEPPERTITLE_KEY", 
    "I18N_NEEDITEMSTEXT_KEY", 
    "I18nConfirmDialogMeta", 
    "ICON_TEXT_FRAMES", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IWalletController", 
    "InfoItemBase", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "MENU", 
    "Money", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RestoreExchangeCreditsMeta", 
    "STEP_SIZE", 
    "ScopeTemplates", 
    "TEXT_COLOR_ID_CREDITS", 
    "TEXT_COLOR_ID_XP", 
    "TEXT_MANAGER_STYLES", 
    "UnlockStats", 
    "_ExchangeCreditsForSlotSubmitter", 
    "_ExchangeCreditsSubmitter", 
    "_ExchangeCreditsSubscriber", 
    "_ExchangeDialogMeta", 
    "_ExchangeItem", 
    "_ExchangeRate", 
    "_ExchangeSubmitterBase", 
    "_ExchangeXpSubmitter", 
    "_GoldToCreditsExchangeRate", 
    "_MultipleExchangeItem", 
    "_RestoreExchangeCreditsSubmitter", 
    "_SingleExchangeItem", 
    "_SlotExchangeItem", 
    "_SlotInfoItem", 
    "_WebProductCreditsExchangeSubmitter", 
    "_WebProductExchangeItem", 
    "_WebProductInfoItem", 
    "_XpTranslationExchangeRate", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "calculateMaxPossibleFreeXp", 
    "decorators", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "handleUserValuesInput", 
    "i18n", 
    "icons", 
    "makeError", 
    "operator", 
    "showExchangeXPDialogWindow", 
    "text_styles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.CONFIRM_EXCHANGE_DIALOG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EXCHANGE_NOT_NEEED_STATE", 
    "MODULE_ICON", 
    "NORMAL_STATE", 
    "NOT_ENOUGH_GOLD_STATE", 
    "PLATFORM_PACK_ICON", 
    "TYPE_CREDITS_EXCHANGE", 
    "TYPE_DETAILED_XP_EXCHANGE", 
    "TYPE_XP_EXCHANGE", 
    "VEHICLE_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeAdjustTuple

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subScheme"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeRGB

- Kind: method
- Signature: (cls, subScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subScheme"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._packRGB

- Kind: method
- Signature: (cls, rgba)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rgba"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorScheme

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getIsColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getRGBA

- Kind: method
- Signature: (self, schemeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemeName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/ColorSchemeManager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEventType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemIconType", 
    "_getSubmitterType", 
    "getEventType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getItemIconType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger", 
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
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger", 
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
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_EXCHANGENONEEDTEXT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_GOLDNOTENOUGHTEXT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDGOLDTEXT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDITEMSSTEPPERTITLE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDITEMSTEXT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18nConfirmDialogMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ICON_TEXT_FRAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_XP_FACTOR", 
    "ALERT", 
    "ARROW_DOWN", 
    "ARROW_DOWN_DISABLED", 
    "ARROW_UP", 
    "ATTENTION", 
    "BONUS_BATTLE", 
    "BPBIT", 
    "BPCOIN", 
    "CLASS1", 
    "CLASS2", 
    "CLASS3", 
    "CLASS4", 
    "CREDITS", 
    "CREDITS_BIG", 
    "CRYSTAL", 
    "DEFRES", 
    "DOUBLE_XP_FACTOR", 
    "ELITE", 
    "ELITE_TANK_XP", 
    "ELITE_XP", 
    "EMPTY", 
    "EQUIP_COIN", 
    "EQUIP_COIN_BIG", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG", 
    "GOLD_DISCOUNT", 
    "LOCK", 
    "RANKED_POINTS", 
    "RENTALS", 
    "REWARD_SHEET", 
    "TANK_DAILYXPFACTOR", 
    "TANK_UNLOCK_PRICE", 
    "TRADE", 
    "VCOIN", 
    "WDR_COIN", 
    "XP", 
    "XP_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getExtraIconInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MAX_SHOW_DISCOUNTS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.STEP_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_COLOR_ID_CREDITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_COLOR_ID_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_MANAGER_STYLES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ALERT_TEXT", 
    "COUNTER_LABEL_TEXT", 
    "COUNTER_TEXT", 
    "CREDITS_TEXT", 
    "CREDITS_TEXT_BIG", 
    "DEFRES_TEXT", 
    "DISABLED_TEXT", 
    "EPIC_TITLE", 
    "EPIC_TITLE_YELLOW", 
    "ERROR_TEXT", 
    "ERR_CURRENCY_TEXT_BIG", 
    "EXP_TEXT", 
    "GOLD_TEXT", 
    "GOLD_TEXT_BIG", 
    "GRAND_TITLE", 
    "GRAND_TITLE_TK", 
    "GRAND_TITLE_YELLOW", 
    "HERO_TITLE", 
    "HERO_TITLE_TK", 
    "HERO_TITLE_YELLOW", 
    "HIGHLIGHT_TEXT", 
    "HIGH_TITLE", 
    "MAIN_BIG_TEXT", 
    "MAIN_TEXT", 
    "MIDDLE_TITLE", 
    "MISSION_STATUS_AVAILABLE", 
    "MISSION_STATUS_UNAVAILABLE", 
    "NEUTRAL_TEXT", 
    "NEUTRAL_TEXT_BIG", 
    "PLAYER_OFFLINE", 
    "PLAYER_ONLINE", 
    "PREMIUM_VEHICLE_NAME", 
    "PROMO_SUB_TITLE", 
    "PROMO_TITLE", 
    "STANDARD_TEXT", 
    "STATS_TEXT", 
    "STATUS_ATTENTION", 
    "STATUS_CRITICAL_TEXT", 
    "STATUS_INFO_TEXT", 
    "STATUS_WARNING_TEXT", 
    "SUCCESS_TEXT", 
    "SUPER_PROMO_TITLE", 
    "TUTORIAL_TEXT", 
    "VEHICLE_NAME", 
    "VEHICLE_STATUS_CRITICAL_TEXT", 
    "VEHICLE_STATUS_CRITICAL_TEXT_SMALL", 
    "VEHICLE_STATUS_INFO_TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehTotalXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getColorScheme", 
    "_getCurrencyFormat", 
    "_getCurrencyIconPath", 
    "_getCurrencyIconStr", 
    "_getExchangeRateItemsIcon", 
    "_getInfoItem", 
    "_getMaxExchangeValue", 
    "_getNeedItemsType", 
    "_getRateToColorScheme", 
    "_getResourceToExchange", 
    "_getType", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getExchangeRateItemsIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getMaxExchangeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getNeedItemsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getRateToColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter.submit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ExchangeCreditsSubscriber__exchangeRatesProvider", 
    "_onStatsChanged", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber._onStatsChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_getExchangeBlockData", 
    "_getGoldToExchange", 
    "_getGoldToExchangeTxt", 
    "_getItemIcon", 
    "_getItemIconType", 
    "_getRGB", 
    "_getResourceToExchangeTxt", 
    "_getState", 
    "_getSubmitter", 
    "_getSubmitterType", 
    "_isEnoughGold", 
    "_makeString", 
    "_needItemsType", 
    "_onStatsChanged", 
    "calculateResourceToExchange", 
    "destroy", 
    "discountsAmountAppliedForExchange", 
    "getEventType", 
    "getExchangeProvider", 
    "getExchangeType", 
    "getResourceAmountToExchangeForGold", 
    "getResourceToExchange", 
    "getType", 
    "getTypeCompDescr", 
    "itemsCache", 
    "makeVO", 
    "submit", 
    "wallet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getExchangeBlockData

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchange

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchangeTxt

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIcon

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIconType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getRGB

- Kind: method
- Signature: (self, colorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "colorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getResourceToExchangeTxt

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getState

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._isEnoughGold

- Kind: method
- Signature: (self, resToExchange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resToExchange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._makeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._needItemsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._onStatsChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.discountsAmountAppliedForExchange

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceAmountToExchangeForGold

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getTypeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.makeVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.submit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInfoItem", 
    "count", 
    "doAction", 
    "infoItem", 
    "itemCD", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.doAction

- Kind: method
- Signature: (self, action, resultType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "resultType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.infoItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_calculateResourceToExchange", 
    "_discountsAmountAppliedForExchange", 
    "_exchangeRate", 
    "_getBaseExchangeRate", 
    "_getExchangeRate", 
    "_getExchangeRateDiscount", 
    "_getExchangeRateDiscountLimit", 
    "_getGoldToExchange", 
    "_getMainResourceAmountForGold", 
    "_getResourceAmountToExchangeForGold", 
    "_isExchangeRateDiscountAvailable", 
    "_isExchangeRateDiscountLimited", 
    "baseExchangeRate", 
    "calculateResourceToExchange", 
    "discountsAmountAppliedForExchange", 
    "exchangeRate", 
    "exchangeRateDiscount", 
    "exchangeRateDiscountLimit", 
    "exchangeRatesProvider", 
    "getExchangeType", 
    "getGoldToExchange", 
    "getResourceAmountToExchangeForGold", 
    "isExchangeRateDiscountAvailable", 
    "isExchangeRateDiscountLimited", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._discountsAmountAppliedForExchange

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getBaseExchangeRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscountLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getGoldToExchange

- Kind: method
- Signature: (self, resourceForExchangeAm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceForExchangeAm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getMainResourceAmountForGold

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getResourceAmountToExchangeForGold

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountLimited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.baseExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.calculateResourceToExchange

- Kind: method
- Signature: (self, resourceAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.discountsAmountAppliedForExchange

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscountLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getExchangeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getGoldToExchange

- Kind: method
- Signature: (self, resourceForExchangeAm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceForExchangeAm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getResourceAmountToExchangeForGold

- Kind: method
- Signature: (self, goldAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountLimited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_getColorScheme", 
    "_getCurrencyFormat", 
    "_getCurrencyIconPath", 
    "_getCurrencyIconStr", 
    "_getExchangeRateItemsIcon", 
    "_getInfoItem", 
    "_getMaxExchangeValue", 
    "_getNeedItemsType", 
    "_getRateToColorScheme", 
    "_getResourceToExchange", 
    "_getType", 
    "colorScheme", 
    "currencyFormat", 
    "currencyIconPath", 
    "currencyIconStr", 
    "destroy", 
    "exchangeRateItemsIcon", 
    "infoItem", 
    "itemCD", 
    "maxExchangeValue", 
    "needItemsType", 
    "rateToColorScheme", 
    "resourceToExchange", 
    "submit", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getExchangeRateItemsIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getMaxExchangeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getNeedItemsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getRateToColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.colorScheme

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyFormat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconStr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.exchangeRateItemsIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.infoItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.maxExchangeValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.needItemsType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.rateToColorScheme

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.resourceToExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.submit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gold", 
      "valueToExchange", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getColorScheme", 
    "_getCurrencyFormat", 
    "_getCurrencyIconPath", 
    "_getCurrencyIconStr", 
    "_getExchangeRateItemsIcon", 
    "_getInfoItem", 
    "_getMaxExchangeValue", 
    "_getNeedItemsType", 
    "_getRateToColorScheme", 
    "_getResourceToExchange", 
    "_getType", 
    "destroy", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getExchangeRateItemsIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getMaxExchangeValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getNeedItemsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getRateToColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.submit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter", 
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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getExchangeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate.getExchangeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem.doAction

- Kind: method
- Signature: (self, action, resultType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "resultType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem.doAction

- Kind: method
- Signature: (self, action, resultType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "resultType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction", 
    "price"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.doAction

- Kind: method
- Signature: (self, action, resultType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "resultType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getExtraIconInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter._getResourceToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction", 
    "price"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem._getInfoItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.doAction

- Kind: method
- Signature: (self, action, resultType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "resultType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getExtraIconInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getExchangeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate.getExchangeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.adisp_async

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.adisp_process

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.calculateMaxPossibleFreeXp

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.getCurrentTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/exchange_rates_with_discounts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.getDiscountsRequiredForExchange

- Kind: function
- Signature: (discounts, goldExchangeAmount, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "discounts", 
      "goldExchangeAmount", 
      "currentTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/exchange/personal_discounts_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.handleUserValuesInput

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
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
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.showExchangeXPDialogWindow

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.CONFIRM_EXCHANGE_DIALOG_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager — INHERITS → gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ICON_TEXT_FRAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isSyncing (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_MANAGER_STYLES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber._onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getExchangeBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchangeTxt (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getResourceToExchangeTxt (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitter (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._isEnoughGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._makeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._needItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getTypeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.infoItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getBaseExchangeRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscountLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getMainResourceAmountForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountLimited (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._exchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.baseExchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscount (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscountLimit (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountLimited (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.colorScheme (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyFormat (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconStr (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.exchangeRateItemsIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.infoItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.maxExchangeValue (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.needItemsType (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.rateToColorScheme (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.resourceToExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:53Z | runtime_introspection | Read-only REPL inventory: 436 symbols and 430 relationships.
