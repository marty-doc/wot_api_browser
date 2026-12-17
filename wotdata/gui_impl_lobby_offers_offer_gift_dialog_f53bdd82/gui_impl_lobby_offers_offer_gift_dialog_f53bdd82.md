# gui.impl.lobby.offers.offer_gift_dialog runtime API

- Module: gui.impl.lobby.offers.offer_gift_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:25Z
- Symbols: 172
- Resources: 0

## Runtime symbols

### gui.impl.lobby.offers.offer_gift_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "DialogButtons", 
    "DialogPricesContent", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "OfferEventData", 
    "OfferGift", 
    "OffersDialogWindowMixin", 
    "OffersPureDialogWindow", 
    "OffersSimpleDialogWindow", 
    "PureDialogBuilder", 
    "PureDialogWindow", 
    "R", 
    "RENT_VALUE_DESCR_BY_TYPE", 
    "RentType", 
    "STORAGE_CONSTANTS", 
    "SimpleDialogBuilder", 
    "SimpleDialogWindow", 
    "_OffersPureDialogBuilder", 
    "_OffersSimpleDialogBuilder", 
    "_logger", 
    "backport", 
    "dependency", 
    "logging", 
    "makeOfferGiftDialog", 
    "partial", 
    "text_styles"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DialogPricesContent__iconAdditionalCost", 
    "_DialogPricesContent__iconMainCost", 
    "_DialogPricesContent__labelAdditionalCost", 
    "_DialogPricesContent__labelMainCost", 
    "_DialogPricesContent__labelTotalCost", 
    "_DialogPricesContent__totalCost", 
    "_DialogPricesContent__valueAdditionalCost", 
    "_DialogPricesContent__valueMainCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/prices_content.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.setData

- Kind: method
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "valueMainCost", 
      "iconMainCost", 
      "labelMainCost", 
      "valueAdditionalCost", 
      "iconAdditionalCost", 
      "labelAdditionalCost", 
      "totalCost", 
      "labelTotalCost"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/prices_content.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent"
}

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext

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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext", 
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

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_data", 
    "_id", 
    "_itemsCache", 
    "_langCode", 
    "_offersProvider", 
    "_receivedGifts", 
    "_tokensCache", 
    "availableGifts", 
    "availableGiftsCount", 
    "availableTokens", 
    "cdnBannerLogoPath", 
    "cdnGiftsBackgroundPath", 
    "cdnGiftsTokenImgPath", 
    "cdnLocFilePath", 
    "cdnLogoPath", 
    "cdnSignBigImgPath", 
    "cdnSignSmallImgPath", 
    "clicksCount", 
    "expiration", 
    "getAllGifts", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFirstGift", 
    "getGift", 
    "getGiftAvailableCount", 
    "giftToken", 
    "giftTokenCount", 
    "id", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isOutOfDate", 
    "isOutOfLimit", 
    "priority", 
    "showBanner", 
    "showInGUI", 
    "showPrice", 
    "showWhenZeroCurrency", 
    "token"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._receivedGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._tokensCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGiftsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnBannerLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsBackgroundPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsTokenImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignBigImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignSmallImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.clicksCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.expiration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getAllGifts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFirstGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGift

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGiftAvailableCount

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftTokenCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showBanner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showInGUI

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showWhenZeroCurrency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_langCode", 
    "bonus", 
    "bonusType", 
    "bonuses", 
    "buttonLabel", 
    "cdnIconPath", 
    "cdnImagePath", 
    "cdnLocFilePath", 
    "description", 
    "fromCdn", 
    "giftCount", 
    "highlight", 
    "icon", 
    "id", 
    "inventoryCount", 
    "isDisabled", 
    "isVehicle", 
    "isWithSlotBonus", 
    "limit", 
    "nationFlag", 
    "price", 
    "rawBonuses", 
    "rentType", 
    "rentValue", 
    "title"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.buttonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.fromCdn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.giftCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.highlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isWithSlotBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.limit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.nationFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rawBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OffersDialogWindowMixin__close", 
    "_OffersDialogWindowMixin__onServerSettingsChange", 
    "_OffersDialogWindowMixin__updatePrice", 
    "_finalize", 
    "_getResultData", 
    "_initialize", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onOffersUpdated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__updatePrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
    "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PureDialogBuilder__appLoader", 
    "_PureDialogBuilder__backImg", 
    "_PureDialogBuilder__buttons", 
    "_PureDialogBuilder__checkboxCheckedByDefault", 
    "_PureDialogBuilder__checkboxLabel", 
    "_PureDialogBuilder__flags", 
    "_PureDialogBuilder__formattedTitle", 
    "_PureDialogBuilder__icon", 
    "_PureDialogBuilder__preset", 
    "_PureDialogBuilder__showBalance", 
    "_PureDialogBuilder__title", 
    "_PureDialogBuilder__titleArgs", 
    "_windowClass", 
    "addButton", 
    "build", 
    "buildInLobby", 
    "setBackImg", 
    "setCheckboxDefaultValue", 
    "setCheckboxLabel", 
    "setFlags", 
    "setFormattedTitle", 
    "setIcon", 
    "setPreset", 
    "setShowBalance", 
    "setTitle", 
    "setTitleArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "soundDown", 
      "rawLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.buildInLobby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setBackImg

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxDefaultValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxLabel

- Kind: method
- Signature: (self, checkboxLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkboxLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFormattedTitle

- Kind: method
- Signature: (self, formattedTitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedTitle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setPreset

- Kind: method
- Signature: (self, preset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setShowBalance

- Kind: method
- Signature: (self, showBalance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showBalance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitleArgs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_addArgsOfModel", 
    "_addArgsOfString", 
    "_getResultData", 
    "addButton", 
    "setBackground", 
    "setFormattedTitle", 
    "setIcon", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfModel

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arrModel", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfString

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arrModel", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "invalidateAll", 
      "soundDown", 
      "rawLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setBackground

- Kind: method
- Signature: (self, backImg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backImg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setFormattedTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedTitle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "title", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SimpleDialogBuilder__formattedMessage", 
    "_SimpleDialogBuilder__message", 
    "_SimpleDialogBuilder__messageArgs", 
    "build", 
    "setFormattedMessage", 
    "setMessage", 
    "setMessageArgs"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setFormattedMessage

- Kind: method
- Signature: (self, formattedMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessageArgs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/builders.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "contentViewModel", 
    "setFormattedMessage", 
    "setMessage"
  ], 
  "bases": [
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setFormattedMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/simple_dialog_window.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "message", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/pub/simple_dialog_window.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_offersProvider", 
    "title"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder"
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_offersProvider", 
    "description", 
    "title"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder"
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder"
}

### gui.impl.lobby.offers.offer_gift_dialog._logger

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

### gui.impl.lobby.offers.offer_gift_dialog.makeOfferGiftDialog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "offerID", 
      "giftID", 
      "cdnTitle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gift_dialog.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gift_dialog.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.offers.offer_gift_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.setData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent — INHERITS → gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getAllGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTime (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGift (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._receivedGifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._tokensCache (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGiftsCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableTokens (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLogoPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.clicksCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.expiration (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftToken (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftTokenCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.id (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferAvailable (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfDate (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfLimit (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.priority (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showBanner (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showInGUI (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showPrice (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.token (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.limit (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonus (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonusType (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonuses (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.buttonLabel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnIconPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnImagePath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnLocFilePath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.description (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.fromCdn (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.giftCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.highlight (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.icon (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.id (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isDisabled (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isVehicle (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isWithSlotBonus (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.nationFlag (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.price (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rawBonuses (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentType (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentValue (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.OfferGift.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__close (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__updatePrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._getResultData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow — INHERITS → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow — INHERITS → gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow — INHERITS → gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow — INHERITS → gui.impl.pub.simple_dialog_window.SimpleDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.addButton (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.build (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.buildInLobby (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setBackImg (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxDefaultValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFlags (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFormattedTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setPreset (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.build (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessageArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder — INHERITS → gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow — DECLARES_METHOD → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow — INHERITS → gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder — INHERITS → gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.description (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder — INHERITS → gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gift_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:25Z | runtime_introspection | Read-only REPL inventory: 172 symbols and 176 relationships.
