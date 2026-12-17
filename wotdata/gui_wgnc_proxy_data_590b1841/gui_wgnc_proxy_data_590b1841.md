# gui.wgnc.proxy_data runtime API

- Module: gui.wgnc.proxy_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:46Z
- Symbols: 220
- Resources: 0

## Runtime symbols

### gui.wgnc.proxy_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BecomeRecruiterItem", 
    "ClanAppAcceptedActionItem", 
    "ClanAppAcceptedItem", 
    "ClanAppDeclinedActionItem", 
    "ClanAppDeclinedItem", 
    "ClanApplicationItem", 
    "ClanInviteAcceptedItem", 
    "ClanInviteDeclinedItem", 
    "ClanInviteItem", 
    "ClanInvitesCreatedItem", 
    "ClanSupplyQuestUpdateMessage", 
    "IBrowserController", 
    "IClanNotificationController", 
    "ILoginManager", 
    "IPromoController", 
    "IPromoLogger", 
    "IReferralProgramController", 
    "ISystemMessages", 
    "MENU", 
    "PaymentMethodChangeItem", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "ProxyDataHolder", 
    "SCH_CLIENT_MSG_TYPE", 
    "ShowAuctionBelowCompetitiveRateMessage", 
    "ShowAuctionLostRateMessage", 
    "ShowAuctionRateErrorMessage", 
    "ShowInBrowserItem", 
    "ShowMapboxEventEndedMessage", 
    "ShowMapboxEventStartedMessage", 
    "ShowMapboxRewardReceivedMessage", 
    "ShowMapboxSurveyAvailableMessage", 
    "ShowReferralWindowItem", 
    "ShowTeaserItem", 
    "UpdateClanNotificationItem", 
    "UpdateRefferalBubbleItem", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebHandlersContainer", 
    "_ClanApplicationActionItem", 
    "_ClanBaseAooItem", 
    "_ClanInviteActionResultItem", 
    "_ClanPersonalAppItem", 
    "_ProxyDataItem", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "g_wgncEvents", 
    "getAccountDatabaseID", 
    "getReferralProgramURL", 
    "logging", 
    "pushBelowCompetitiveRateMessage", 
    "pushRateErrorMessage", 
    "showPaymentMethodLinkNotification", 
    "showPaymentMethodUnlinkNotification", 
    "showRecruiterAward", 
    "showReferralProgramWindow"
  ]
}

### gui.wgnc.proxy_data.BecomeRecruiterItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.BecomeRecruiterItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.BecomeRecruiterItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.BecomeRecruiterItem.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.BecomeRecruiterItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanAppAcceptedActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanApplicationActionItem"
  ]
}

### gui.wgnc.proxy_data.ClanAppAcceptedActionItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanAppAcceptedActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanAppAcceptedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanPersonalAppItem"
  ]
}

### gui.wgnc.proxy_data.ClanAppAcceptedItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanAppAcceptedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanAppDeclinedActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanApplicationActionItem"
  ]
}

### gui.wgnc.proxy_data.ClanAppDeclinedActionItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanAppDeclinedActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanAppDeclinedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanPersonalAppItem"
  ]
}

### gui.wgnc.proxy_data.ClanAppDeclinedItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanAppDeclinedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanApplicationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAccountID", 
    "getActiveApplicationsCount", 
    "getApplicationID", 
    "getID", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanBaseAooItem"
  ]
}

### gui.wgnc.proxy_data.ClanApplicationItem.getAccountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanApplicationItem.getActiveApplicationsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanApplicationItem.getApplicationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanApplicationItem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanApplicationItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteAcceptedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanInviteActionResultItem"
  ]
}

### gui.wgnc.proxy_data.ClanInviteAcceptedItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteAcceptedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteDeclinedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanInviteActionResultItem"
  ]
}

### gui.wgnc.proxy_data.ClanInviteDeclinedItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteDeclinedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAccountDbID", 
    "getActiveInvitesCount", 
    "getClanId", 
    "getClanName", 
    "getClanTag", 
    "getID", 
    "getInviteId", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanBaseAooItem"
  ]
}

### gui.wgnc.proxy_data.ClanInviteItem.getAccountDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getActiveInvitesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getClanId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getClanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getInviteId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInviteItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInvitesCreatedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAccountIDs", 
    "getInviteIds", 
    "getNewInvitesCount", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getAccountIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getInviteIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getNewInvitesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getName", 
    "getProgress", 
    "getStatus", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.proxy_data.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.proxy_data.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliases"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "count", 
      "isIncrement"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

### gui.wgnc.proxy_data.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

### gui.wgnc.proxy_data.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

### gui.wgnc.proxy_data.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.proxy_data.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

### gui.wgnc.proxy_data.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/promo.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.proxy_data.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

### gui.wgnc.proxy_data.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

### gui.wgnc.proxy_data.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

### gui.wgnc.proxy_data.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.MENU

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

### gui.wgnc.proxy_data.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.MENU", 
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

### gui.wgnc.proxy_data.PaymentMethodChangeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.PaymentMethodChangeItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.PaymentMethodChangeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.PaymentMethodChangeItem.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.PaymentMethodChangeItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.PromoLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgnc.proxy_data.PromoLogSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgnc.proxy_data.ProxyDataHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "all", 
    "getItemByType", 
    "hasItemType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.ProxyDataHolder.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ProxyDataHolder.getItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ProxyDataHolder.hasItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowAuctionBelowCompetitiveRateMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowAuctionLostRateMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionLostRateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionLostRateMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowAuctionRateErrorMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionRateErrorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionRateErrorMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowInBrowserItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShowInBrowserItem__getTitle", 
    "browserCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

### gui.wgnc.proxy_data.ShowInBrowserItem._ShowInBrowserItem__getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowInBrowserItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowInBrowserItem.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem", 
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

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowMapboxEventEndedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventEndedMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventEndedMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowMapboxEventStartedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventStartedMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventStartedMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowMapboxRewardReceivedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ShowMapboxSurveyAvailableMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowReferralWindowItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowReferralWindowItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowReferralWindowItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowReferralWindowItem.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowReferralWindowItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowTeaserItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_loginManager", 
    "_promoCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.ShowTeaserItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowTeaserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.ShowTeaserItem.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.ShowTeaserItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.UpdateClanNotificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_notificationCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.UpdateClanNotificationItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.UpdateClanNotificationItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.UpdateClanNotificationItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.UpdateClanNotificationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_referralCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.UpdateRefferalBubbleItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem.show

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.UpdateRefferalBubbleItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.WebHandlersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_webHandlers", 
    "addWebHandler", 
    "getWebHandler", 
    "removeWebHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data.WebHandlersContainer.addWebHandler

- Kind: method
- Signature: (cls, name, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.WebHandlersContainer.getWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.WebHandlersContainer.removeWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanApplicationActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAccountID", 
    "getApplicationID"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data._ClanApplicationActionItem.getAccountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanApplicationActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanApplicationActionItem.getApplicationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanApplicationActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanBaseAooItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data._ClanBaseAooItem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanBaseAooItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanInviteActionResultItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountID", 
    "getID", 
    "getInviteId"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getAccountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getInviteId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanPersonalAppItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getApplicationId", 
    "getClanId", 
    "getClanName", 
    "getClanTag"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

### gui.wgnc.proxy_data._ClanPersonalAppItem.getApplicationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ProxyDataItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.proxy_data._ProxyDataItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ProxyDataItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._ProxyDataItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.proxy_data._ProxyDataItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data._logger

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

### gui.wgnc.proxy_data.adisp_process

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

### gui.wgnc.proxy_data.getAccountDatabaseID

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
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.getReferralProgramURL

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/referral_program/referral_program_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.pushBelowCompetitiveRateMessage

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

### gui.wgnc.proxy_data.pushRateErrorMessage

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

### gui.wgnc.proxy_data.showPaymentMethodLinkNotification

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
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.showPaymentMethodUnlinkNotification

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
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.proxy_data.showRecruiterAward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.proxy_data.showReferralProgramWindow

- Kind: function
- Signature: (url=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1331, 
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

- gui.wgnc.proxy_data.BecomeRecruiterItem — DECLARES_METHOD → gui.wgnc.proxy_data.BecomeRecruiterItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.BecomeRecruiterItem — DECLARES_METHOD → gui.wgnc.proxy_data.BecomeRecruiterItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.BecomeRecruiterItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppAcceptedActionItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanAppAcceptedActionItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppAcceptedActionItem — INHERITS → gui.wgnc.proxy_data._ClanApplicationActionItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppAcceptedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanAppAcceptedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppAcceptedItem — INHERITS → gui.wgnc.proxy_data._ClanPersonalAppItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppDeclinedActionItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanAppDeclinedActionItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppDeclinedActionItem — INHERITS → gui.wgnc.proxy_data._ClanApplicationActionItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppDeclinedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanAppDeclinedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppDeclinedItem — INHERITS → gui.wgnc.proxy_data._ClanPersonalAppItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanApplicationItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanApplicationItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanApplicationItem.getActiveApplicationsCount (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanApplicationItem.getApplicationID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanApplicationItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanApplicationItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem — INHERITS → gui.wgnc.proxy_data._ClanBaseAooItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteAcceptedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteAcceptedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteAcceptedItem — INHERITS → gui.wgnc.proxy_data._ClanInviteActionResultItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteDeclinedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteDeclinedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteDeclinedItem — INHERITS → gui.wgnc.proxy_data._ClanInviteActionResultItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getAccountDbID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getActiveInvitesCount (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getClanId (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getClanName (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getClanTag (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getInviteId (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInviteItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem — INHERITS → gui.wgnc.proxy_data._ClanBaseAooItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInvitesCreatedItem.getAccountIDs (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInvitesCreatedItem.getInviteIds (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInvitesCreatedItem.getNewInvitesCount (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem — DECLARES_METHOD → gui.wgnc.proxy_data.ClanInvitesCreatedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getName (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getProgress (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getStatus (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.delBrowser (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.getBrowser (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.load (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — DECLARES_METHOD → gui.wgnc.proxy_data.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IClanNotificationController — DECLARES_METHOD → gui.wgnc.proxy_data.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController — DECLARES_METHOD → gui.wgnc.proxy_data.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController — DECLARES_METHOD → gui.wgnc.proxy_data.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.fini (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.getPreference (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.init (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.stopWgc (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_METHOD → gui.wgnc.proxy_data.ILoginManager.writePreferences (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_PROPERTY → gui.wgnc.proxy_data.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_PROPERTY → gui.wgnc.proxy_data.ILoginManager.servers (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager — DECLARES_PROPERTY → gui.wgnc.proxy_data.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController — DECLARES_PROPERTY → gui.wgnc.proxy_data.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.proxy_data.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IPromoLogger — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoLogger.fini (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoLogger.logAction (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger — DECLARES_METHOD → gui.wgnc.proxy_data.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_METHOD → gui.wgnc.proxy_data.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_METHOD → gui.wgnc.proxy_data.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_METHOD → gui.wgnc.proxy_data.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_METHOD → gui.wgnc.proxy_data.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_PROPERTY → gui.wgnc.proxy_data.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.wgnc.proxy_data.IReferralProgramController — DECLARES_PROPERTY → gui.wgnc.proxy_data.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.wgnc.proxy_data.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.ISystemMessages — DECLARES_METHOD → gui.wgnc.proxy_data.ISystemMessages.destroy (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages — DECLARES_METHOD → gui.wgnc.proxy_data.ISystemMessages.init (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages — DECLARES_METHOD → gui.wgnc.proxy_data.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages — DECLARES_METHOD → gui.wgnc.proxy_data.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages — DECLARES_PROPERTY → gui.wgnc.proxy_data.ISystemMessages.proto (Runtime property descriptor)
- gui.wgnc.proxy_data.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.browser_customtitle (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.classesShort (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.contextmenu (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.datetime_months (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.datetime_months_full (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.datetime_months_short (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.denunciation (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.header_level (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.header_vehicletype (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.internetProviderName (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.internetProviderTariff (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.levels (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.levels_roman (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.loading_battletypes (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.nations (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.tank_params (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — DECLARES_METHOD → gui.wgnc.proxy_data.MENU.tankmen (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.PaymentMethodChangeItem — DECLARES_METHOD → gui.wgnc.proxy_data.PaymentMethodChangeItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.PaymentMethodChangeItem — DECLARES_METHOD → gui.wgnc.proxy_data.PaymentMethodChangeItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.PaymentMethodChangeItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.PromoLogActions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.proxy_data.PromoLogSourceType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.proxy_data.ProxyDataHolder — DECLARES_METHOD → gui.wgnc.proxy_data.ProxyDataHolder.all (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder — DECLARES_METHOD → gui.wgnc.proxy_data.ProxyDataHolder.getItemByType (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder — DECLARES_METHOD → gui.wgnc.proxy_data.ProxyDataHolder.hasItemType (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionLostRateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionLostRateMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowInBrowserItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowInBrowserItem._ShowInBrowserItem__getTitle (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowInBrowserItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowInBrowserItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem — INHERITS → gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowInBrowserItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage — DECLARES_METHOD → gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowReferralWindowItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowReferralWindowItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowReferralWindowItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowReferralWindowItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowReferralWindowItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowTeaserItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowTeaserItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowTeaserItem — DECLARES_METHOD → gui.wgnc.proxy_data.ShowTeaserItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowTeaserItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.UpdateClanNotificationItem — DECLARES_METHOD → gui.wgnc.proxy_data.UpdateClanNotificationItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateClanNotificationItem — DECLARES_METHOD → gui.wgnc.proxy_data.UpdateClanNotificationItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateClanNotificationItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem — DECLARES_METHOD → gui.wgnc.proxy_data.UpdateRefferalBubbleItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem — DECLARES_METHOD → gui.wgnc.proxy_data.UpdateRefferalBubbleItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.proxy_data.WebHandlersContainer.addWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.proxy_data.WebHandlersContainer.getWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.proxy_data.WebHandlersContainer.removeWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.WebHandlersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanApplicationActionItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanApplicationActionItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanApplicationActionItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanApplicationActionItem.getApplicationID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanApplicationActionItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanBaseAooItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanBaseAooItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanBaseAooItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanInviteActionResultItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanInviteActionResultItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanInviteActionResultItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanInviteActionResultItem.getInviteId (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanPersonalAppItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanPersonalAppItem.getApplicationId (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanPersonalAppItem.getClanId (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanPersonalAppItem.getClanName (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem — DECLARES_METHOD → gui.wgnc.proxy_data._ClanPersonalAppItem.getClanTag (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ProxyDataItem — DECLARES_METHOD → gui.wgnc.proxy_data._ProxyDataItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data._ProxyDataItem — DECLARES_METHOD → gui.wgnc.proxy_data._ProxyDataItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data._ProxyDataItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.proxy_data — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.wgnc.proxy_data — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:46Z | runtime_introspection | Read-only REPL inventory: 220 symbols and 213 relationships.
