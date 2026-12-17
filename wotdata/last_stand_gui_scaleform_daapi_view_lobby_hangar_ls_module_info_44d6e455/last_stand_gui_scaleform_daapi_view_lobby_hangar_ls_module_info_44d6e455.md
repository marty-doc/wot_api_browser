# last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:13Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EventModuleBlockTooltipData", 
    "IItemsCache", 
    "LSModuleInfoWindow", 
    "MENU", 
    "ModuleInfoWindow", 
    "R", 
    "View", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "contexts", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getEffectsBlockConstructor", 
    "_getHeaderBlockConstructor", 
    "_getInventoryBlockConstructor"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleBlockTooltipData"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getEffectsBlockConstructor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/tooltips/event.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getHeaderBlockConstructor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/tooltips/event.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getInventoryBlockConstructor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/tooltips/event.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache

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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/hangar/ls_module_info.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU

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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU", 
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

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "_settingsCore", 
    "_updateModuleInfo", 
    "itemsCache", 
    "lobbyContext", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/ModuleInfoWindow.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow._updateModuleInfo

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/ModuleInfoWindow.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/ModuleInfoWindow.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/ModuleInfoWindow.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSpace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hintID", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View"
}

### last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info._ms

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getEffectsBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getHeaderBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData._getInventoryBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.EventModuleBlockTooltipData — INHERITS → gui.shared.tooltips.module.ModuleBlockTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.LSModuleInfoWindow — INHERITS → gui.Scaleform.daapi.view.lobby.ModuleInfoWindow.ModuleInfoWindow (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterBonusLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterDescriptionLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterInfluenceLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterLimitLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterQualityLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.boosterTypeLocale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.browser_customtitle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.classesShort (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.contextmenu (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.cst_item_ctx_menu (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months_full (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_months_short (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_weekdays_full (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.datetime_weekdays_short (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.denunciation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.getNationTreeTitle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_level (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_vehicletype (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.header_vehicletype_elite (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.internetProviderName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.internetProviderTariff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.levels (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.levels_roman (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.loading_battletypes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.loading_battletypes_desc (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.moduleinfo_compatible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.nations (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tank_params (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU.tankmen (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow._updateModuleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow.onCancelClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow.onWindowClose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.ModuleInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View._destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.canBeClosed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getCurrentScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getParentWindow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getSubContainersSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.getUniqueName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.initSoundManager (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.isViewModal (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.isVisible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.onFocusIn (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setCurrentScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setParentWindow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setUniqueName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.setupContextHints (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.alias (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.key (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.layer (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.settings (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.soundManager (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.uiImpl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.uniqueName (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View.viewScope (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info — IMPORTS → gui.shared.tooltips.contexts (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.hangar.ls_module_info — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:13Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 84 relationships.
