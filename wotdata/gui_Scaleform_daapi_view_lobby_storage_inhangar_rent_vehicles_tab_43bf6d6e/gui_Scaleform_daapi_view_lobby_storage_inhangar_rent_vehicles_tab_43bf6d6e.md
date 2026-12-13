# gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:52Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRentalsController", 
    "MENU", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentLeftFormatter", 
    "RentVehiclesTabView", 
    "RentVehiclesTabViewMeta", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "_RentStorageCarouselFilter", 
    "_RentVehiclesDataProvider", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getRentBattlesLeftStr", 
    "getRentLeftStr", 
    "getRentRankedSeasonLeftStr", 
    "getRentSeasonLeftStr", 
    "getRentTimeLeftStr", 
    "getRentWinsLeftStr", 
    "getUntilTimeLeftStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentBattlesLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentRankedSeasonLeftStr

- Kind: method
- Signature: (self, rentData, timeStyle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentSeasonLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentTimeLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentWinsLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getUntilTimeLeftStr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RentVehiclesTabView__onCacheResync", 
    "_RentVehiclesTabView__updateVehicles", 
    "_buildItems", 
    "_createDataProvider", 
    "_dispose", 
    "_getItemTypeID", 
    "_getVO", 
    "_itemsCache", 
    "_populate", 
    "_rentalsCtrl", 
    "removeItem", 
    "showItemInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentVehiclesTabViewMeta.RentVehiclesTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.removeItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.showItemInfo

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "removeItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta.removeItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "save"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_addCriteria", 
    "_buildVehicle", 
    "applyFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._addCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._ms

- Kind: function
- Signature: (key, *args, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView — INHERITS → gui.Scaleform.daapi.view.meta.RentVehiclesTabViewMeta.RentVehiclesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter — INHERITS → gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:52Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 195 relationships.
