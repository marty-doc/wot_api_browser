# gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:29Z
- Symbols: 230
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "CompensationType", 
    "Currency", 
    "DefaultVehPreviewDataProvider", 
    "GUI_NATIONS_ORDER_INDEX_REVERSED", 
    "IItemsCache", 
    "IVehPreviewDataProvider", 
    "ItemPackTypeGroup", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "Money", 
    "R", 
    "RES_ICONS", 
    "STORE_CONSTANTS", 
    "TOOLTIPS_CONSTANTS", 
    "Vehicle", 
    "_CUSTOM_OFFER_ACTION_PERCENT", 
    "_createOfferVO", 
    "_createVehicleVO", 
    "_getRentTooltipData", 
    "_logger", 
    "_ms", 
    "_vehicleComparisonKey", 
    "absolute_import", 
    "backport", 
    "collapseItemsPack", 
    "dependency", 
    "factory", 
    "getBWFormatter", 
    "getCompensateItemsCount", 
    "getCouponBonusesForItemPack", 
    "getCouponDiscountForItemPack", 
    "getDataMultiVehicles", 
    "getDataOneVehicle", 
    "getStyle", 
    "getTillTimeString", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "makeTooltip", 
    "moneyWithIcon", 
    "nations", 
    "text_styles", 
    "typing", 
    "vehicle_collector_helper"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.CompensationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_DefaultVehPreviewDataProvider__getCompensationData", 
    "_DefaultVehPreviewDataProvider__getCustomOfferData", 
    "_DefaultVehPreviewDataProvider__getWarningInfo", 
    "_DefaultVehPreviewDataProvider__itemsCache", 
    "_DefaultVehPreviewDataProvider__packCompensation", 
    "getBuyType", 
    "getBuyingPanelData", 
    "getItemPackBuyingPanelData", 
    "getItemsPackData", 
    "getOffersBuyingPanelData", 
    "getOffersData", 
    "packCouponData", 
    "separateItemsPack"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCompensationData

- Kind: method
- Signature: (self, itemsPack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCustomOfferData

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getWarningInfo

- Kind: method
- Signature: (data, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__packCompensation

- Kind: method
- Signature: (value, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyType

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyingPanelData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemPackBuyingPanelData

- Kind: method
- Signature: (self, data, itemsPack, couponSelected, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemsPackData

- Kind: method
- Signature: (self, vehicle, items, vehicleItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersBuyingPanelData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersData

- Kind: method
- Signature: (self, offers, activeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.packCouponData

- Kind: method
- Signature: (self, itemsPack, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.separateItemsPack

- Kind: method
- Signature: (packItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getBuyType", 
    "getBuyingPanelData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyType

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyingPanelData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.ItemPackTypeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._CUSTOM_OFFER_ACTION_PERCENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._createOfferVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._createVehicleVO

- Kind: function
- Signature: (rawItem, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._getRentTooltipData

- Kind: function
- Signature: (offer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._logger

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._vehicleComparisonKey

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.collapseItemsPack

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCompensateItemsCount

- Kind: function
- Signature: (rawItem, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCouponBonusesForItemPack

- Kind: function
- Signature: (itemsPack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCouponDiscountForItemPack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getDataMultiVehicles

- Kind: function
- Signature: (itemsPack, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getDataOneVehicle

- Kind: function
- Signature: (itemsPack, vehicle, vehicleGroupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getStyle

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getTillTimeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.moneyWithIcon

- Kind: function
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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.CompensationType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCompensationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCustomOfferData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getWarningInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__packCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemPackBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemsPackData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.packCouponData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.separateItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.ItemPackTypeGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → gui.shared.utils.vehicle_collector_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:29Z | runtime_introspection | Read-only REPL inventory: 230 symbols and 220 relationships.
