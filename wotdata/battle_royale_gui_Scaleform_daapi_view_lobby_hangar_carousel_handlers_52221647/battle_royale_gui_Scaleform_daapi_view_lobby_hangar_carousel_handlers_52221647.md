# battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:19Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE_STATS_ENABLED", 
    "BRVehicleContextMenuHandler", 
    "MENU", 
    "SimpleVehicleCMHandler", 
    "VEHICLE", 
    "absolute_import", 
    "prbDispatcherProperty", 
    "shared_events"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BATTLE_ROYALE_STATS_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "getVehCD", 
    "getVehInvID", 
    "prbDispatcher", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.showVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/handlers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "buyVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "itemsCache", 
    "sellVehicle", 
    "showVehicleInfo", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.buyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.sellVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.showVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.showVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.VEHICLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._clearFlashValues (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._generateOptions (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler._initFlashValues (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.getVehCD (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.getVehInvID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.showVehicleStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.BRVehicleContextMenuHandler — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.browser_customtitle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.classesShort (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.contextmenu (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months_full (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_months_short (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.denunciation (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_level (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_vehicletype (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.internetProviderName (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.internetProviderTariff (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.levels (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.levels_roman (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.loading_battletypes (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.nations (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tank_params (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU.tankmen (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler._generateOptions (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.buyVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.getVehCD (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.getVehInvID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.sellVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.showVehicleInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler.showVehicleStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.SimpleVehicleCMHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.VEHICLE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.carousel.handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:19Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.
