# gui.wgnc.xml.proxy_data_parsers runtime API

- Module: gui.wgnc.xml.proxy_data_parsers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:11Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.wgnc.xml.proxy_data_parsers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection"
}

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection"
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromArray

- Kind: method
- Signature: (data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromXML

- Kind: method
- Signature: (cls, data, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parse

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parseXML

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

### gui.wgnc.xml.proxy_data_parsers.ProxyDataItemParser_v2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

### gui.wgnc.xml.proxy_data_parsers.SectionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser"
}

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.getTagName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser"
}

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser"
}

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.parse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.parse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser"
}

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser"
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser"
}

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser"
}

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
}

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
}

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser"
}

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser"
}

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.parse

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser"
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
  "callable": true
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

- 2026-12-13T12:31:11Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 107 relationships.
