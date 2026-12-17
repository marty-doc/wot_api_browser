# gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window runtime API

- Module: gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:24Z
- Symbols: 291
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "ChannelCarouselEvent", 
    "DATA_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FORTIFICATIONS", 
    "FORTIFICATION_ALIASES", 
    "FortBattleRoomWindowMeta", 
    "IStrongholdListener", 
    "LOG_DEBUG", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_TYPE", 
    "R", 
    "RES_ICONS", 
    "SELECTOR_BATTLE_TYPES", 
    "StrongholdBattleRoom", 
    "StrongholdBattleRoomWindow", 
    "SystemMessages", 
    "TARGET_ID", 
    "TOOLTIPS", 
    "absolute_import", 
    "backport", 
    "clans_fmts", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "i18n", 
    "icons", 
    "isLeaguesEnabled", 
    "messages", 
    "prbPeripheriesHandlerProperty", 
    "selectorUtils", 
    "settings", 
    "stored_window", 
    "text_styles", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT.window_unit_message_invalidlevelerror

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBER_SPORT_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.DATA_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS.getDirection

- Kind: method
- Signature: (cls, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATION_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "CLAN_BATTLE_BATTLE_TODAY", 
    "CLAN_BATTLE_BATTLE_TOMORROW", 
    "CLAN_BATTLE_BEGINS", 
    "CLAN_BATTLE_DEFENCE", 
    "CLAN_BATTLE_IS_IN_BATTLE", 
    "CLAN_BATTLE_OFFENCE", 
    "DISCONNECT_VIEW_ALIAS", 
    "DISCONNECT_VIEW_LINCKAGE", 
    "FLASH_ALIASES", 
    "FORT_BATTLE_RESULTS_WINDOW_ALIAS", 
    "FORT_BATTLE_RESULTS_WINDOW_UI", 
    "FORT_BATTLE_ROOM_LIST_VIEW_PY", 
    "FORT_BATTLE_ROOM_LIST_VIEW_UI", 
    "FORT_BATTLE_ROOM_VIEW_PY", 
    "FORT_BATTLE_ROOM_VIEW_UI", 
    "FORT_BATTLE_ROOM_WINDOW_ALIAS", 
    "FORT_BATTLE_ROOM_WINDOW_UI", 
    "FORT_CLAN_BATTLE_LIST_VIEW_PY", 
    "FORT_CLAN_BATTLE_LIST_VIEW_UI", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_PY", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_UI", 
    "FORT_CLAN_STATISTICS_WINDOW_ALIAS", 
    "FORT_CLAN_STATISTICS_WINDOW_UI", 
    "FORT_FITTING_SELECT_POPOVER_UI", 
    "FORT_FIXED_PLAYERS_WINDOW_ALIAS", 
    "FORT_RESERVE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_UI", 
    "MAIN_VIEW_ALIAS", 
    "MAIN_VIEW_LINKAGE", 
    "PYTHON_ALIASES", 
    "STATES", 
    "STATE_BUILDING", 
    "STATE_FOUNDATION", 
    "STATE_FOUNDATION_DEF", 
    "STATE_TROWEL", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_WINDOW_ALIAS", 
    "STRONGHOLD_SEND_INVITES_WINDOW_PY", 
    "STRONGHOLD_SEND_INVITES_WINDOW_UI", 
    "STRONGHOLD_VIEW_ALIAS", 
    "STRONGHOLD_VIEW_UI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setInfoS", 
    "as_setWaitingS", 
    "as_setWindowTitleS", 
    "onBrowseClanBattles", 
    "onCreatedBattleRoom", 
    "onJoinClanBattle", 
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setInfoS

- Kind: method
- Signature: (self, visible, message, buttonLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visible", 
      "message", 
      "buttonLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setWaitingS

- Kind: method
- Signature: (self, visible, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onBrowseClanBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onCreatedBattleRoom

- Kind: method
- Signature: (self, battleID, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleID", 
      "peripheryId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onJoinClanBattle

- Kind: method
- Signature: (self, rallyId, slotIndex, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rallyId", 
      "slotIndex", 
      "peripheryId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "onCommanderIsReady", 
    "onEventFrozenVehiclesChanged", 
    "onPlayersMatching", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onCommanderIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onEventFrozenVehiclesChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onPlayersMatching

- Kind: method
- Signature: (self, isPlayersMatchingInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPlayersMatchingInProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onSlotVehileFiltersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdDoBattleQueue

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isFirstBattle", 
      "readyButtonEnabled", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateHeader

- Kind: method
- Signature: (self, header, isFirstBattle, isUnitFreezed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "isUnitFreezed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateReserve

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateTimer

- Kind: method
- Signature: (self, timer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "TIMER_GLOW_COLORS", 
    "_StrongholdBattleRoom__destroyChangeModeWindow", 
    "_StrongholdBattleRoom__forceUpdateBuildings", 
    "_StrongholdBattleRoom__getClientID", 
    "_StrongholdBattleRoom__onFightButtonUpdated", 
    "_StrongholdBattleRoom__onReserveSelectHandler", 
    "_StrongholdBattleRoom__onUpdateFilterVehicles", 
    "_StrongholdBattleRoom__onUserDataChanged", 
    "_StrongholdBattleRoom__onUserStatusUpdated", 
    "_StrongholdBattleRoom__packFilterItem", 
    "_StrongholdBattleRoom__packFiltersData", 
    "_StrongholdBattleRoom__packTypeFiltersItems", 
    "_StrongholdBattleRoom__postMinimiseFilterUpdate", 
    "_StrongholdBattleRoom__setFilters", 
    "_StrongholdBattleRoom__setMemberStatus", 
    "_StrongholdBattleRoom__setReadyStatus", 
    "_StrongholdBattleRoom__setVehicles", 
    "_StrongholdBattleRoom__unitActive", 
    "_StrongholdBattleRoom__updateReserve", 
    "_StrongholdBattleRoom__validateNationGroup", 
    "_closeSendInvitesWindow", 
    "_dispose", 
    "_getVehicleSelectorDescription", 
    "_makeFortClanBattleRoomVO", 
    "_onCacheResync", 
    "_onMatchmakingTimerChanged", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_rebuildCandidatesDP", 
    "_selectReserve", 
    "_setActionButtonState", 
    "_updateBuildings", 
    "_updateConfigureButtonState", 
    "_updateMembersData", 
    "_updateMiniMapData", 
    "_updateOpenRoomBattleState", 
    "_updateRallyData", 
    "_updateReadyDirections", 
    "_updateReserves", 
    "_updateTableHeader", 
    "_updateTitle", 
    "appLoader", 
    "browserCtrl", 
    "chooseVehicleRequest", 
    "initCandidatesDP", 
    "invalidateStrongholdWaiting", 
    "inviteFriendRequest", 
    "isPlayerInUnit", 
    "itemsCache", 
    "onEventFrozenVehiclesChanged", 
    "onFiltersChange", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onTimerAlert", 
    "onUnfrozenVehicleSlotClick", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitSettingChanged", 
    "onUnitVehiclesChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer", 
    "openConfigureWindow", 
    "resetFilters", 
    "setProxy", 
    "toggleRoomStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__destroyChangeModeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__forceUpdateBuildings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onFightButtonUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onReserveSelectHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUpdateFilterVehicles

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUserDataChanged

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packFilterItem

- Kind: method
- Signature: (vType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packFiltersData

- Kind: method
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packTypeFiltersItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__postMinimiseFilterUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setFilters

- Kind: method
- Signature: (self, slotIndex, filterState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "filterState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setMemberStatus

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setReadyStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__unitActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__updateReserve

- Kind: method
- Signature: (self, groupType, reserveData, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "groupType", 
      "reserveData", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__validateNationGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._closeSendInvitesWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._getVehicleSelectorDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._makeFortClanBattleRoomVO

- Kind: method
- Signature: (self, mapId, headerDescr, mineClanName, enemyClanName, waitForBattleDescr, isMapEnabled, isBattleTimerVisible, isSortie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "mapId", 
      "headerDescr", 
      "mineClanName", 
      "enemyClanName", 
      "waitForBattleDescr", 
      "isMapEnabled", 
      "isBattleTimerVisible", 
      "isSortie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onMatchmakingTimerChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._rebuildCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._selectReserve

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._setActionButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateBuildings

- Kind: method
- Signature: (self, currentBattle, enemyClan, battleIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentBattle", 
      "enemyClan", 
      "battleIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateConfigureButtonState

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFirstBattle", 
      "readyButtonEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateMembersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateMiniMapData

- Kind: method
- Signature: (self, currentBattle, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentBattle", 
      "clan"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateOpenRoomBattleState

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateRallyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateReadyDirections

- Kind: method
- Signature: (self, readyButtonEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "readyButtonEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateReserves

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateTableHeader

- Kind: method
- Signature: (self, maxPlayerCount, maxLegCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxPlayerCount", 
      "maxLegCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateTitle

- Kind: method
- Signature: (self, isSortie, direction, resourceMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isSortie", 
      "direction", 
      "resourceMultiplier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.chooseVehicleRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.initCandidatesDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.invalidateStrongholdWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.inviteFriendRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.isPlayerInUnit

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onEventFrozenVehiclesChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onFiltersChange

- Kind: method
- Signature: (self, slotIndex, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onSlotVehileFiltersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdDoBattleQueue

- Kind: method
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isFirstBattle", 
      "readyButtonEnabled", 
      "reserveOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onTimerAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnfrozenVehicleSlotClick

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateHeader

- Kind: method
- Signature: (self, header, isFirstBattle, isUnitFreezed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "isUnitFreezed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateReserve

- Kind: method
- Signature: (self, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateTimer

- Kind: method
- Signature: (self, timer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.openConfigureWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.resetFilters

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.setProxy

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.toggleRoomStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_StrongholdBattleRoomWindow__addPlayerNotification", 
    "_StrongholdBattleRoomWindow__changeAutoSearchState", 
    "_StrongholdBattleRoomWindow__clearState", 
    "_StrongholdBattleRoomWindow__handleUnitWindowHide", 
    "_StrongholdBattleRoomWindow__handleWindowRename", 
    "_StrongholdBattleRoomWindow__initState", 
    "_StrongholdBattleRoomWindow__registerOnMatchmakingTimerChangedListener", 
    "_StrongholdBattleRoomWindow__showPlayerSearchState", 
    "_StrongholdBattleRoomWindow__updateWindowOpenState", 
    "_dispose", 
    "_onMatchmakingTimerChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "autoSearchCancel", 
    "getBrowserViewAlias", 
    "getFlashAliases", 
    "getPrbType", 
    "getPythonAliases", 
    "getRoomViewAlias", 
    "onPlayersMatching", 
    "onStrongholdDataChanged", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUnitAutoSearchFinished", 
    "onUnitErrorReceived", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitRejoin", 
    "onWindowMinimize", 
    "prbPeripheriesHandler", 
    "refresh", 
    "showStrongholdWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__addPlayerNotification

- Kind: method
- Signature: (self, key, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__changeAutoSearchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__clearState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__handleUnitWindowHide

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__handleWindowRename

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__initState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__registerOnMatchmakingTimerChangedListener

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__showPlayerSearchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__updateWindowOpenState

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._dispose

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._onMatchmakingTimerChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._populate

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.autoSearchCancel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getBrowserViewAlias

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getFlashAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getPrbType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getPythonAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getRoomViewAlias

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onPlayersMatching

- Kind: method
- Signature: (self, isPlayersMatchingInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPlayersMatchingInProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdMaintenance

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdOnReadyStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitAutoSearchFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.prbPeripheriesHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.showStrongholdWaiting

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room_window.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.isLeaguesEnabled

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.prbPeripheriesHandlerProperty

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.stored_window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBERSPORT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.CYBER_SPORT_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.DATA_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FORTIFICATION_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onBrowseClanBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onCreatedBattleRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.onJoinClanBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.FortBattleRoomWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.IStrongholdListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__addPlayerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__changeAutoSearchState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__clearState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__handleUnitWindowHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__handleWindowRename (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__initState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__registerOnMatchmakingTimerChangedListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__showPlayerSearchState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._StrongholdBattleRoomWindow__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._onMatchmakingTimerChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.autoSearchCancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getBrowserViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getFlashAliases (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getPrbType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getPythonAliases (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.getRoomViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onPlayersMatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.showStrongholdWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow.prbPeripheriesHandler (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — INHERITS → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoomWindow — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__destroyChangeModeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__forceUpdateBuildings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onFightButtonUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onReserveSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUpdateFilterVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUserDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packFilterItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packFiltersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__packTypeFiltersItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__postMinimiseFilterUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setReadyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__setVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__unitActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__updateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._StrongholdBattleRoom__validateNationGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._makeFortClanBattleRoomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onMatchmakingTimerChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._selectReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateBuildings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateConfigureButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateMiniMapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateOpenRoomBattleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateReadyDirections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateTableHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.invalidateStrongholdWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnfrozenVehicleSlotClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.onUpdateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.openConfigureWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.setProxy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom.toggleRoomStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — INHERITS → gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.StrongholdBattleRoom — INHERITS → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.prbPeripheriesHandlerProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window.stored_window — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room_window — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:24Z | runtime_introspection | Read-only REPL inventory: 291 symbols and 302 relationships.
