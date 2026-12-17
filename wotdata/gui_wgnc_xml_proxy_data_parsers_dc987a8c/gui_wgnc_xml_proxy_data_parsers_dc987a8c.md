# gui.wgnc.xml.proxy_data_parsers runtime API

- Module: gui.wgnc.xml.proxy_data_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:53Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.proxy_data_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "ParsersCollection", 
    "PromoDataParser", 
    "ProxyDataItemParser_v2", 
    "SectionParser", 
    "_BecomeRecruiterParser", 
    "_ClanAppAcceptedActionParser", 
    "_ClanAppAcceptedParser", 
    "_ClanAppActionParser", 
    "_ClanAppDeclinedActionParser", 
    "_ClanAppDeclinedParser", 
    "_ClanApplicationParser", 
    "_ClanInviteAcceptedParser", 
    "_ClanInviteActionParser", 
    "_ClanInviteDeclinedParser", 
    "_ClanInviteParser", 
    "_ClanInvitesCreatedParser", 
    "_ClanNotificationParser", 
    "_ClanPersonalAppParser", 
    "_ClanSupplyQuestUpdatedParser", 
    "_IntegratedAuctionBelowCompetitiveRateParser", 
    "_IntegratedAuctionLostRateParser", 
    "_IntegratedAuctionRateErrorParser", 
    "_MapboxEventEndedParser", 
    "_MapboxEventStartedParser", 
    "_MapboxRewardReceivedParser", 
    "_MapboxSurveyAvailableParser", 
    "_PaymentMethodChangeParser", 
    "_PaymentMethodLinkParser", 
    "_PaymentMethodUnlinkParser", 
    "_ProxyDataItemsParser", 
    "_ReferralBubbleParser", 
    "_ShowInBrowserParser", 
    "_ShowPromoParser", 
    "_ShowReferralWindowParser", 
    "_logger", 
    "json", 
    "logging", 
    "parseSize", 
    "proxy_data"
  ]
}

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_parsers", 
    "clear", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__abstractParse

- Kind: method
- Signature: (cls, data, extractor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "extractor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromArray

- Kind: method
- Signature: (data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromXML

- Kind: method
- Signature: (cls, data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parse

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parseXML

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/parsers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.ProxyDataItemParser_v2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_readString", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser._readString

- Kind: method
- Signature: (self, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/shared_parsers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItemClass", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser._getItemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser._createItem

- Kind: method
- Signature: (self, cId, cName, cTag, appId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cId", 
      "cName", 
      "cTag", 
      "appId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItemClass", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser._getItemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItemClass", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser._getItemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser._createItem

- Kind: method
- Signature: (self, cId, cName, cTag, appId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cId", 
      "cName", 
      "cTag", 
      "appId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser._createItem

- Kind: method
- Signature: (self, account_id, invite_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "account_id", 
      "invite_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser._createItem

- Kind: method
- Signature: (self, account_id, invite_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "account_id", 
      "invite_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser._createItem

- Kind: method
- Signature: (self, account_id, invite_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "account_id", 
      "invite_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ClanInvitesCreatedParser__getItems", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser._ClanInvitesCreatedParser__getItems

- Kind: method
- Signature: (self, sectionName, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionName", 
      "section"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createItem", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser._createItem

- Kind: method
- Signature: (self, cId, cName, cTag, appId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cId", 
      "cName", 
      "cTag", 
      "appId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.parse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.parse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.ParsersCollection"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/proxy_data_parsers.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.xml.proxy_data_parsers._logger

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

### gui.wgnc.xml.proxy_data_parsers.parseSize

- Kind: function
- Signature: (sizeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sizeStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/wgnc_helpers.py", 
    "first_line": 4, 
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

- gui.wgnc.xml.proxy_data_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.ParsersCollection — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.ParsersCollection — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.ProxyDataItemParser_v2 — INHERITS → gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser._ClanInvitesCreatedParser__getItems (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser — INHERITS → gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser — INHERITS → gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser — DECLARES_METHOD → gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser — INHERITS → gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.xml.proxy_data_parsers — IMPORTS → gui.wgnc.proxy_data (Runtime module namespace reference)
- gui.wgnc.xml.proxy_data_parsers — IMPORTS → json (Runtime module namespace reference)
- gui.wgnc.xml.proxy_data_parsers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:53Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 107 relationships.
