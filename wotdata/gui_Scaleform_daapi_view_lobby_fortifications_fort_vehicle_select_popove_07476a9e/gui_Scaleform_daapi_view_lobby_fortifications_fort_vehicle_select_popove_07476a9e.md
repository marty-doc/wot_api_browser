# gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:21Z
- Symbols: 549
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CSVehicleSelectEvent", 
    "CYBERSPORT", 
    "FORTIFICATIONS", 
    "FortVehicleSelectPopover", 
    "FortVehicleSelectPopoverMeta", 
    "FrozenVehiclesConstants", 
    "IItemsCache", 
    "IUnitListener", 
    "MENU", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "StrongholdEvent", 
    "TOOLTIPS", 
    "VEHICLE_TYPES_ORDER", 
    "VEH_COMPARE", 
    "Vehicle", 
    "VehicleSelectorBase", 
    "_IGNORED_VEHICLE_STATES", 
    "absolute_import", 
    "convertState", 
    "dependency", 
    "getButtonsAssetPath", 
    "getSmallIconPath", 
    "getTypeSmallIconPath", 
    "getVehicleCriteria", 
    "makeHtmlString", 
    "makeString", 
    "makeTooltip", 
    "packHeaderColumnData", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CSVehicleSelectEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 231, 
  "attribute_names": [
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTSELECTED", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTVALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_VALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_TITLE", 
    "BUTTON_CHOOSEVEHICLES_SELECTED", 
    "BUTTON_MEDALLION_ADDSLOTSETTINGS", 
    "BUTTON_MEDALLION_AVAILABLEQUANTITY", 
    "BUTTON_MEDALLION_CHOOSEVEHICLE", 
    "CSANIMATION_APPLYBTN_LABEL", 
    "CSANIMATION_DESCRIPTION", 
    "CSANIMATION_HEADER", 
    "INTROVIEW_LEFTBLOCK_BTNLABEL", 
    "INTROVIEW_LEFTBLOCK_DESCR", 
    "INTROVIEW_LEFTBLOCK_HEADER", 
    "INTROVIEW_RIGHTBLOCK_BTNLABEL", 
    "INTROVIEW_RIGHTBLOCK_DESCR", 
    "INTROVIEW_RIGHTBLOCK_HEADER", 
    "INVITESANDREQUESTSWINDOW_ACCEPTED", 
    "INVITESANDREQUESTSWINDOW_CANCELLED", 
    "INVITESANDREQUESTSWINDOW_OFFICERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_ONLYINVITESCHECKBOX", 
    "INVITESANDREQUESTSWINDOW_OWNERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_PLAYERNAME", 
    "INVITESANDREQUESTSWINDOW_REJECTED", 
    "INVITESANDREQUESTSWINDOW_STATUS", 
    "INVITESANDREQUESTSWINDOW_TITLE", 
    "INVITESANDREQUESTSWINDOW_WINDOWTITLE", 
    "RALLYINFO_PROFILEBTN_LABEL", 
    "RESPAWN_CHATHEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_HEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_NOTREADY", 
    "RESPAWN_ENEMYTEAMSTATUS_READY", 
    "RESPAWN_FIGHT_LABEL", 
    "RESPAWN_FIGHT_STATUS_COMMANDER", 
    "RESPAWN_FIGHT_STATUS_PRIVATE", 
    "RESPAWN_STATUS_INFO", 
    "RESPAWN_STATUS_READY", 
    "RESPAWN_STATUS_WARNING", 
    "RESPAWN_TEAM_POINTS", 
    "RESPAWN_TEAM_TEAMMEMBERS", 
    "RESPAWN_TEAM_TEAMVEHICLESSTUB", 
    "SELECTEDFORMATION_JOINUNITSECTION_HEADER", 
    "SQUADWINDOW_WAITINGFORBATTLE", 
    "STATICFORMATIONSTATSVIEW_SEASONFILTER", 
    "TEXTLOADING_LOADING", 
    "UNITVIEW_HEADER", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CANCELLBL", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXSECONDS", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_MAINTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CANCELLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_MAINTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CANCELLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CXTDNMMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMYRESPAWN_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMY_MAINTEXT", 
    "WINDOW_AUTOSEARCH_WAITINGPLAYERS_MAINTEXT", 
    "WINDOW_BACKBTNLBL", 
    "WINDOW_INTRO_AUTO_BTN", 
    "WINDOW_INTRO_AUTO_BTNLBL", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_DISABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_ENABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_TITLE", 
    "WINDOW_INTRO_AUTO_DESCRIPTION", 
    "WINDOW_INTRO_AUTO_TITLE", 
    "WINDOW_INTRO_AUTO_VEHICLELBL", 
    "WINDOW_INTRO_CREATE_BTN_ADDPLAYERS", 
    "WINDOW_INTRO_CREATE_BTN_ASSEMBLETEAM", 
    "WINDOW_INTRO_CREATE_BTN_JOINTEAM", 
    "WINDOW_INTRO_CREATE_BTN_LOOK", 
    "WINDOW_INTRO_CREATE_BTN_PRIVATE_SEESTAFF", 
    "WINDOW_INTRO_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_BTN", 
    "WINDOW_INTRO_SEARCH_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_TITLE", 
    "WINDOW_INTRO_TEAM_DESCRIPTION_CREATEBATTLEROOM", 
    "WINDOW_INTRO_TITLE", 
    "WINDOW_INTRO_UNAVAILABLEWAITING", 
    "WINDOW_ROSTERSLOTSETTINGS_BOTTOMRESULT", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_RANGE", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_VEHICLE", 
    "WINDOW_ROSTERSLOTSETTINGS_TITLE", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_CANCELBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_HEADERTEXT", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_NATIONFIELDSET", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_SUBMITBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLELEVEL", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLETYPE", 
    "WINDOW_STATICRALLYINFO_CANCELBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOINBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOININFO_ALREADYJOINED", 
    "WINDOW_STATICRALLYINFO_JOININFO_APPLICATIONCOOLDOWN", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESS", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESSOTHER", 
    "WINDOW_STATICRALLYINFO_JOININFO_JOIN", 
    "WINDOW_STATICRALLYINFO_LADDERINFO", 
    "WINDOW_STATICRALLYINFO_NOAWARDS", 
    "WINDOW_STATICRALLYINFO_NORALLYSELECTED", 
    "WINDOW_STATICRALLYINFO_STATICRALLY_STATSWINSPERCENT", 
    "WINDOW_STATICRALLYINFO_STATSBATTLESCOUNT", 
    "WINDOW_TITLE", 
    "WINDOW_UNITLISTVIEW_CREATE_BTN", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_COMMON", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_MEMBER", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_MEMBER", 
    "WINDOW_UNITLISTVIEW_FOUNDTEAMSDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOITEMS", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_BTN", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOUNITSELECTED", 
    "WINDOW_UNITLISTVIEW_REFRESHLIST", 
    "WINDOW_UNITLISTVIEW_RENDERER_NEXT", 
    "WINDOW_UNITLISTVIEW_RENDERER_PREVIOUS", 
    "WINDOW_UNITLISTVIEW_RENDERER_REQUIREDVEHICLES", 
    "WINDOW_UNITLISTVIEW_RENDERER_SHOWMORE", 
    "WINDOW_UNITLISTVIEW_SELECTEDTEAM", 
    "WINDOW_UNITLISTVIEW_SORT_LABEL", 
    "WINDOW_UNITLISTVIEW_TEAM", 
    "WINDOW_UNITLISTVIEW_TEAMDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_TITLE", 
    "WINDOW_UNITLISTVIEW_VEHICLES", 
    "WINDOW_UNIT_APPLYSLOTSSETTINGS", 
    "WINDOW_UNIT_AUTORECRUIT", 
    "WINDOW_UNIT_CANCELSLOTSETTINGS", 
    "WINDOW_UNIT_CANDIDATES", 
    "WINDOW_UNIT_CANDIDATES_LEGIONARIES", 
    "WINDOW_UNIT_CANDIDATES_TEAM", 
    "WINDOW_UNIT_CHAT", 
    "WINDOW_UNIT_CLOSEROOM", 
    "WINDOW_UNIT_DESCRIPTION", 
    "WINDOW_UNIT_DESCRIPTIONDEFAULT", 
    "WINDOW_UNIT_FIGHT", 
    "WINDOW_UNIT_INVITEFRIEND", 
    "WINDOW_UNIT_LEAVE", 
    "WINDOW_UNIT_LOCKSLOT", 
    "WINDOW_UNIT_MESSAGE_CANDIDATE", 
    "WINDOW_UNIT_MESSAGE_CURFEW", 
    "WINDOW_UNIT_MESSAGE_FALLOUTGROUPNOTREADY", 
    "WINDOW_UNIT_MESSAGE_FALLOUTLEVEL", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_LEVELRANGE", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_REQUIREDLEVEL", 
    "WINDOW_UNIT_MESSAGE_FORTIFICATIONNOTAVAILABLE", 
    "WINDOW_UNIT_MESSAGE_GETNOTREADY", 
    "WINDOW_UNIT_MESSAGE_GETREADY", 
    "WINDOW_UNIT_MESSAGE_HAS_FROZEN_VEHICLES", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERY", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYBATTLE", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYSORTIE", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_ENUM", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_UNRESOLVED", 
    "WINDOW_UNIT_MESSAGE_IN_PLAYERS_MATCHING", 
    "WINDOW_UNIT_MESSAGE_LEVEL", 
    "WINDOW_UNIT_MESSAGE_MAINTENANCE", 
    "WINDOW_UNIT_MESSAGE_MINSLOTS", 
    "WINDOW_UNIT_MESSAGE_PLAY_LIMITS_IS_ACTIVE", 
    "WINDOW_UNIT_MESSAGE_PREVIEWVEHICLEISPRESENT", 
    "WINDOW_UNIT_MESSAGE_READY", 
    "WINDOW_UNIT_MESSAGE_SQUADINBATTLE", 
    "WINDOW_UNIT_MESSAGE_TAKESLOTINROSTER", 
    "WINDOW_UNIT_MESSAGE_UNITISFULL", 
    "WINDOW_UNIT_MESSAGE_UNITISLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_BROKEN", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_CREWNOTFULL", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ISINBATTLE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_NOTENOUGHVEHICLES", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_RENTISOVER", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ROTATIONGROUPLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT.window_unit_message_invalidlevelerror

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/CYBERSPORT.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 130, 
  "attribute_names": [
    "BATTLEQUEUE_CLANPOSITION", 
    "BATTLEQUEUE_POSITION", 
    "BATTLEQUEUE_SEARCHENEMY", 
    "BATTLEQUEUE_WAITBATTLE", 
    "BATTLEQUEUE_YOURTEAM", 
    "CLANLISTWINDOW_TABLE_MEMBERNAME", 
    "CLANLISTWINDOW_TABLE_MONTHMINING", 
    "CLANLISTWINDOW_TABLE_ROLE", 
    "CLANLISTWINDOW_TABLE_WEEKMINING", 
    "DISCONNECTED_WARNING", 
    "DISCONNECTED_WARNINGDESCRIPTIONCENTERUNAVAILABLE", 
    "DISCONNECTED_WARNINGDESCRIPTIONROAMING", 
    "FORTBATTLEROOM_LISTHEADER_CLANPLAYERS", 
    "FORTBATTLEROOM_LISTHEADER_LEGIONARIESPLAYERS", 
    "FORTVEHPOPOVER_BTNSAVE", 
    "INSPIRE_INSPIRED", 
    "INSPIRE_INSPIRING", 
    "MAINWINDOW_MAINTENANCE_BODY", 
    "MAINWINDOW_MAINTENANCE_BUTTON", 
    "MAINWINDOW_MAINTENANCE_HEADER", 
    "ORDERS_ADDITIONAL_BRIEFING_2_0", 
    "ORDERS_COMBAT_PAYMENTS_2_0", 
    "ORDERS_MILITARY_EXERCISES_2_0", 
    "ORDERS_TACTICAL_TRAINING_2_0", 
    "RESERVES_TOOLTIP_ADDITIONALAPPLYEFFECT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_ARTILLERYSUPPORT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_INSPIRE", 
    "RESERVES_TOOLTIP_DISABLEDINBATTLE", 
    "RESERVES_TOOLTIP_DISABLEDREQUISITION", 
    "RESERVES_TOOLTIP_EMPTY", 
    "RESERVES_TOOLTIP_INSTORAGE", 
    "RESERVES_TOOLTIP_LEVEL", 
    "RESERVES_TOOLTIP_MAINAPPLYEFFECT", 
    "RESERVES_TOOLTIP_READYTOSELECT", 
    "RESERVES_TOOLTIP_SELECTED", 
    "RESERVES_TOOLTIP_WITHOUTPERMISSION", 
    "RESERVES_TOOLTIP_WITHPERMISSION", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "ROSTER_CLANMEMBERSNOTENOUGH", 
    "SORTIE_INTROVIEW_FORTBATTLES_AVAILABLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_ENDOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETODAY", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETOMORROW", 
    "SORTIE_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "SORTIE_INTROVIEW_TITLE", 
    "SORTIE_LISTVIEW_ENTERBTN", 
    "SORTIE_LISTVIEW_ENTERTEXT", 
    "SORTIE_LISTVIEW_NOTSELECTED", 
    "SORTIE_LISTVIEW_TEAMMEMBERS", 
    "SORTIE_LISTVIEW_TEAMVEHICLESSTUB", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY_SEARCH", 
    "SORTIE_ROOM_CANDIDATES", 
    "SORTIE_ROOM_CHAT", 
    "SORTIE_ROOM_DESCRIPTION", 
    "SORTIE_ROOM_FIGHT", 
    "SORTIE_ROOM_INVITEFRIENDS", 
    "SORTIE_ROOM_LEAVEBTN", 
    "SORTIE_ROOM_LEVEL", 
    "SORTIE_ROOM_MEMBERS", 
    "SORTIE_ROOM_NOTREADY", 
    "SORTIE_ROOM_READY", 
    "SORTIE_ROOM_TITLE", 
    "SORTIE_SLOT_EMPTYSLOT", 
    "SORTIE_SLOT_TAKEPLACE", 
    "SORTIE_VEHICLESELECTOR_DESCRIPTION", 
    "STRONGHOLDBUILDS_DIRECTION", 
    "STRONGHOLDBUILDS_DIRECTIONENEMY", 
    "STRONGHOLDBUILDS_DIRECTION_A", 
    "STRONGHOLDBUILDS_DIRECTION_B", 
    "STRONGHOLDBUILDS_DIRECTION_C", 
    "STRONGHOLDBUILDS_DIRECTION_D", 
    "STRONGHOLDBUILDS_MAPNAME", 
    "STRONGHOLDBUILDS_MAPUNKNOWN", 
    "STRONGHOLDBUILDS_POINT1", 
    "STRONGHOLDBUILDS_POINT2", 
    "STRONGHOLDBUILDS_POINT3", 
    "STRONGHOLDBUILDS_POINT4", 
    "STRONGHOLDBUILDS_POINT5", 
    "STRONGHOLDBUILDS_POINT6", 
    "STRONGHOLDBUILDS_REWARDFIRSTTIME", 
    "STRONGHOLDBUILDS_REWARDPOINT1", 
    "STRONGHOLDBUILDS_REWARDPOINT2", 
    "STRONGHOLDBUILDS_REWARDPOINT3", 
    "STRONGHOLDBUILDS_REWARDPOINT4", 
    "STRONGHOLDBUILDS_REWARDPOINT5", 
    "STRONGHOLDBUILDS_REWARDPOINT6", 
    "STRONGHOLDBUILDS_REWARDREQUISITION", 
    "STRONGHOLDBUILDS_TOTALDESCRIPTION", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLESTATUS", 
    "STRONGHOLDBUTTONS_MAKEVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEVISIBLESTATUS", 
    "STRONGHOLDDIRECTION_A", 
    "STRONGHOLDDIRECTION_B", 
    "STRONGHOLDDIRECTION_C", 
    "STRONGHOLDDIRECTION_D", 
    "STRONGHOLDDIRECTION_ENUM", 
    "STRONGHOLDINFO_SORTIE", 
    "STRONGHOLDINFO_STRONGHOLD", 
    "STRONGHOLDMAP_RANDOMMAP", 
    "STRONGHOLDPOPOVER_COMMANDERHEADER", 
    "STRONGHOLDPOPOVER_HEADER", 
    "STRONGHOLDRESERVE_BOOST", 
    "STRONGHOLDRESERVE_HEAVYTRUCKS", 
    "STRONGHOLDRESERVE_REQUISITION", 
    "STRONGHOLDRESERVE_SUPPORT", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITION", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITIONREQUISITION", 
    "STRONGHOLDRESERVE_TOOLTIP_HEAVYTRUCKSACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_REQUISITIONACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_SUPPORTACTIVATION", 
    "STRONGHOLDSLOT_SELECTEDVEHICLESCOUNT", 
    "STRONGHOLDTABLE_RATING", 
    "STRONGHOLDTABLE_ROSTER", 
    "STRONGHOLDTABLE_TECH", 
    "STRONGHOLDTITLE_SORTIE", 
    "STRONGHOLDTITLE_STRONGHOLD", 
    "STRONGHOLDTOOLTIPS_CROSSSWORDS", 
    "STRONGHOLDTOOLTIPS_FORTTITLE", 
    "STRONGHOLDTOOLTIPS_HOURS", 
    "STRONGHOLDTOOLTIPS_MINUTS", 
    "STRONGHOLDTOOLTIPS_SORTIETITLE", 
    "STRONGHOLD_TEAMHEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "UNIT_WINDOW_WILLSEARCHPLAYERS", 
    "getDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS.getDirection

- Kind: method
- Signature: (cls, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "direction"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/FORTIFICATIONS.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_FortVehicleSelectPopover__createFilterToggles", 
    "_FortVehicleSelectPopover__getAssetPath", 
    "_FortVehicleSelectPopover__getIsVehicleFrozen", 
    "_FortVehicleSelectPopover__getIsVehicleReady", 
    "_FortVehicleSelectPopover__initControls", 
    "_dispose", 
    "_getHeader", 
    "_initFilter", 
    "_isSelected", 
    "_makeVehicleVOAction", 
    "_parseFilters", 
    "_populate", 
    "addButtonClicked", 
    "applyFilters", 
    "initFilters", 
    "itemsCache", 
    "onFilterChange", 
    "onFrozenChange", 
    "setVehicleSelected", 
    "updateAddButtonLabel", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta", 
    "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__createFilterToggles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getAssetPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "assetType", 
      "extension"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ".png"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleFrozen

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__initControls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._initFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "isMain", 
      "level", 
      "compatibleOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "none", 
      "False", 
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._isSelected

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._makeVehicleVOAction

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._parseFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.addButtonClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.applyFilters

- Kind: method
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "level", 
      "isMain", 
      "hangarOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.initFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFilterChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFrozenChange

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.setVehicleSelected

- Kind: method
- Signature: (self, dbID, autoClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "autoClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateAddButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onFilterChange", 
    "onFrozenChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFilterChange

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortVehicleSelectPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFrozenChange

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortVehicleSelectPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FrozenVehiclesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_VEHICLES_FROZEN", 
    "E_SPARE_PARTS_CHANGED", 
    "E_VEHICLE_FREEZE", 
    "E_VEHICLE_FREEZE_ALL", 
    "E_VEHICLE_UNFREEZE", 
    "E_VEHICLE_UNFREEZE_ALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.StrongholdEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STRONGHOLD_ACTIVATED", 
    "STRONGHOLD_DATA_UNAVAILABLE", 
    "STRONGHOLD_DEACTIVATED", 
    "STRONGHOLD_LOADED", 
    "STRONGHOLD_ON_TIMER", 
    "STRONGHOLD_VEHICLES_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 188, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEH

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE.cartpopover_configurationtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEH_COMPARE.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initFilter", 
    "_makeVehicleVOAction", 
    "_parseFilters", 
    "_updateData", 
    "_updateFilter", 
    "getFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._initFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "isMain", 
      "level", 
      "compatibleOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "none", 
      "False", 
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._makeVehicleVOAction

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._parseFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allVehicles", 
      "compatiblePredicate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nation", 
      "vehicleType", 
      "isMain", 
      "level", 
      "compatibleOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "none", 
      "False", 
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_selector_base.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.convertState

- Kind: function
- Signature: (vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.getButtonsAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "button", 
      "extension"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ".png"
    ], 
    "filename": "scripts/client/gui/Scaleform/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.getSmallIconPath

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.getTypeSmallIconPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "isElite"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.getVehicleCriteria

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "levelsRange", 
      "inHangar", 
      "isHideFrozen", 
      "checkIsFrozen"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.makeString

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.packHeaderColumnData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "columnID", 
      "btnWidth", 
      "btnHeight", 
      "label", 
      "icon", 
      "tooltip", 
      "direction", 
      "showSeparator", 
      "textAlign", 
      "enabled", 
      "verticalTextAlign"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "descending", 
      "True", 
      "center", 
      "False", 
      "bottom"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/formatters.py", 
    "first_line": 10, 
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

- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CSVehicleSelectEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFrozenChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__createFilterToggles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getAssetPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._parseFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.addButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFrozenChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateAddButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — INHERITS → gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FrozenVehiclesConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.StrongholdEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._parseFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase.getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:21Z | runtime_introspection | Read-only REPL inventory: 549 symbols and 543 relationships.
