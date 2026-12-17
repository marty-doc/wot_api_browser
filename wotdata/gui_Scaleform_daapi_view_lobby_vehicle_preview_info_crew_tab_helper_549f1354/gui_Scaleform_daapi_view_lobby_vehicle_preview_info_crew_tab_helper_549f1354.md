# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:40Z
- Symbols: 271
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "CrewConstants", 
    "GIRL_EMPTY", 
    "ItemPackType", 
    "MAX_SKILL_LEVEL", 
    "NEW_SKILL_ICON", 
    "NO_TANKMAN", 
    "PreviewTankman", 
    "R", 
    "TOOLTIPS", 
    "Tankman", 
    "TankmanDescr", 
    "_SIMPLE_SKILL", 
    "_SimpleSkill", 
    "absolute_import", 
    "backport", 
    "first", 
    "getBigIconPath", 
    "getCrewPreviewTitle", 
    "getCustomHeader", 
    "getCustomTitle", 
    "getPreviewCrewMemberArgs", 
    "isValidCrewForVehicle", 
    "makeString", 
    "makeTmanDescrByTmanData", 
    "namedtuple", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.GIRL_EMPTY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.NEW_SKILL_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_previewData", 
    "backportSkillList", 
    "bigIconPath", 
    "extensionLessIcon", 
    "fullUserName", 
    "previewVehicleName"
  ], 
  "bases": [
    "gui.shared.gui_items.Tankman.Tankman"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.backportSkillList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.bigIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.previewVehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLevel", 
      "skillNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cd", 
      "numSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "useFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xp", 
      "truncateXP", 
      "isCheckForEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restrictionType", 
      "errorMessage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "xpReuseFraction", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xpReuseFraction", 
      "throwIfNoChange", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleType", 
      "commanderTutorXpBonusFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullOnly", 
      "withFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currSkillsCount", 
      "currSkillLevel", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillsNum", 
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lastSkillLevel", 
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curUtilization"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleDescrType", 
      "isCheckWotPlus"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fromSkillLevel", 
      "skillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldSkillName", 
      "newSkillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newVehicleTypeID", 
      "newSkillsEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "isPremium", 
      "isFemale", 
      "fnGroupID", 
      "firstNameID", 
      "lnGroupID", 
      "lastNameID", 
      "iGroupID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "idxInCrew", 
      "equipment"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SIMPLE_SKILL

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "crewCustomName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "extensionLessIconName", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SimpleSkill(name, crewCustomName, userName, extensionLessIconName)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "crewCustomName", 
    "extensionLessIconName", 
    "name", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SimpleSkill object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SimpleSkill object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.crewCustomName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.extensionLessIconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getBigIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCrewPreviewTitle

- Kind: function
- Signature: (title, itemCrew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "title", 
      "itemCrew"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCustomHeader

- Kind: function
- Signature: (customCrew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customCrew"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCustomTitle

- Kind: function
- Signature: (skill, role, forOne)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skill", 
      "role", 
      "forOne"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getPreviewCrewMemberArgs

- Kind: function
- Signature: (isCustom, slotIdx, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isCustom", 
      "slotIdx", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.isValidCrewForVehicle

- Kind: function
- Signature: (tankmenItems, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankmenItems", 
      "roles"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.makeString

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.makeTmanDescrByTmanData

- Kind: function
- Signature: (tmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tmanData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.backportSkillList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.bigIconPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.previewVehicleName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman — INHERITS → gui.shared.gui_items.Tankman.Tankman (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._updateRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.respecialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.gid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.group (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.kpi (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._equippedSkinID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.availableSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canLearnSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getKpi (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasNewSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isRestorable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rebuildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.combinedRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.descriptor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.dismissedAt (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.firstUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.iconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isDismissed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isFemale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInNativeTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isUntrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.lastUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.loreDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nationID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rankUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.realRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsMap (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skinID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleInvID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.crewCustomName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.extensionLessIconName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:40Z | runtime_introspection | Read-only REPL inventory: 271 symbols and 258 relationships.
