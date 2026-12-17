# gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:56Z
- Symbols: 180
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_ROYALE_STATISTICS_LAYOUT", 
    "BaseDictStatisticsVO", 
    "DIALOGS", 
    "DSUtils", 
    "FALLOUT_STATISTICS_LAYOUT", 
    "GUI_NATIONS", 
    "ILobbyContext", 
    "MENU", 
    "PROFILE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PUtils", 
    "Profile7x7StatisticsVO", 
    "ProfileAllStatisticsVO", 
    "ProfileDictStatisticsVO", 
    "ProfileEpicRandomStatisticsVO", 
    "ProfileFalloutStatisticsVO", 
    "ProfileFortStatisticsVO", 
    "ProfileGlobalMapStatisticsVO", 
    "ProfileHistoricalStatisticsVO", 
    "ProfileRanked10x10StatisticsVO", 
    "ProfileRankedStatisticsVO", 
    "ProfileStatisticsBattleRoyaleVO", 
    "R", 
    "STATISTICS_LAYOUT", 
    "StaticProfile7x7StatisticsVO", 
    "VEHICLE_TYPES_ORDER", 
    "_VOData", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatChartsData", 
    "getAvailableNationsNames", 
    "getChartsFullData", 
    "getDetailedStatisticsData", 
    "getFortAvgLoot", 
    "getNationIndex", 
    "getStatisticsVO", 
    "getVOMapping", 
    "getVehStatsByLevel", 
    "getVehStatsByNation", 
    "getVehStatsByTypes", 
    "i18n", 
    "layouts", 
    "namedtuple", 
    "nations", 
    "packAvgDmgLditItemData", 
    "packAvgXPLditItemData", 
    "setChartDataPercentages", 
    "style", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1122, 
  "attribute_names": [
    "ACCOUNTCOMPLETION_ACCOUNTALREADYHASEMAIL", 
    "ACCOUNTCOMPLETION_ACTIVATE_BUTTON", 
    "ACCOUNTCOMPLETION_ACTIVATE_COUNTDOWNTEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_ENTERCREDENTIALSAGAIN", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYDIED", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYERROR", 
    "ACCOUNTCOMPLETION_ACTIVATE_MISSPELL", 
    "ACCOUNTCOMPLETION_ACTIVATE_TEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_TITLE", 
    "ACCOUNTCOMPLETION_ACTIVATE_TOOMANYINCORRECTTRIES", 
    "ACCOUNTCOMPLETION_ADD", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_SUBTITLE", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_TITLE", 
    "ACCOUNTCOMPLETION_CANCEL", 
    "ACCOUNTCOMPLETION_EMAILALREADYTAKEN", 
    "ACCOUNTCOMPLETION_EMAILFORBIDDEN", 
    "ACCOUNTCOMPLETION_EMAILISTOOLONG", 
    "ACCOUNTCOMPLETION_EMAILISTOOSHORT", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_TITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ERROR_CODEALREADYSENT", 
    "ACCOUNTCOMPLETION_EMAILPROVIDERBANNED", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRY", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRYHEADER", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDNAME", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDPLACEHOLDER", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLE", 
    "ACCOUNTCOMPLETION_ERRORISWRONG", 
    "ACCOUNTCOMPLETION_LATER", 
    "ACCOUNTCOMPLETION_REWARDSTITLE", 
    "ACCOUNTCOMPLETION_SUBMIT", 
    "ACCOUNTCOMPLETION_WAITING_QUEUE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLETIMED", 
    "ALL_ENUM", 
    "BARRACKSEXPANDNOTENOUGHMONEY_CANCEL", 
    "BARRACKSEXPANDNOTENOUGHMONEY_MESSAGE", 
    "BARRACKSEXPANDNOTENOUGHMONEY_SUBMIT", 
    "BARRACKSEXPANDNOTENOUGHMONEY_TITLE", 
    "BARRACKSEXPAND_CANCEL", 
    "BARRACKSEXPAND_MESSAGE", 
    "BARRACKSEXPAND_SUBMIT", 
    "BARRACKSEXPAND_TITLE", 
    "BATTLEROYALE_PREBATTLE_CANCEL", 
    "BATTLEROYALE_PREBATTLE_MESSAGE", 
    "BATTLEROYALE_PREBATTLE_SUBMIT", 
    "BATTLEROYALE_PREBATTLE_TITLE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_TITLE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_TITLE", 
    "BUYCONFIRMATION_CANCEL", 
    "BUYCONFIRMATION_MESSAGE", 
    "BUYCONFIRMATION_MESSAGECOMBINE", 
    "BUYCONFIRMATION_STRINGEQUIPMENT_SUBMIT", 
    "BUYCONFIRMATION_SUBMIT", 
    "BUYCONFIRMATION_TITLE", 
    "BUYINSTALLCONFIRMATION_CANCEL", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_HIGHLIGHTENTEXT", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_POSTFIX", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_PREFIX", 
    "BUYINSTALLCONFIRMATION_MESSAGE", 
    "BUYINSTALLCONFIRMATION_MESSAGECOMBINE", 
    "BUYINSTALLCONFIRMATION_SUBMIT", 
    "BUYINSTALLCONFIRMATION_TITLE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_CANCEL", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_MESSAGE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_SUBMIT", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_TITLE", 
    "BUYSLOTCONFIRMATION_CANCEL", 
    "BUYSLOTCONFIRMATION_MESSAGE", 
    "BUYSLOTCONFIRMATION_SUBMIT", 
    "BUYSLOTCONFIRMATION_TITLE", 
    "BUYSLOTNOTENOUGH_CREDITS_CANCEL", 
    "BUYSLOTNOTENOUGH_CREDITS_MESSAGE", 
    "BUYSLOTNOTENOUGH_CREDITS_SUBMIT", 
    "BUYSLOTNOTENOUGH_CREDITS_TITLE", 
    "BUYSLOTNOTENOUGH_GOLD_CANCEL", 
    "BUYSLOTNOTENOUGH_GOLD_MESSAGE", 
    "BUYSLOTNOTENOUGH_GOLD_SUBMIT", 
    "BUYSLOTNOTENOUGH_GOLD_TITLE", 
    "BUYSLOTSHOPCONFIRMATION_CANCEL", 
    "BUYSLOTSHOPCONFIRMATION_MESSAGECOMBINE", 
    "BUYSLOTSHOPCONFIRMATION_SUBMIT", 
    "BUYSLOTSHOPCONFIRMATION_TITLE", 
    "BUYSLOT_HANGARSLOT_HEADER", 
    "BUYVEHICLEWINDOW_AMMOCHECKBOX", 
    "BUYVEHICLEWINDOW_CANCELBTN", 
    "BUYVEHICLEWINDOW_CREWINVEHICLE", 
    "BUYVEHICLEWINDOW_FREERENTSLOT", 
    "BUYVEHICLEWINDOW_FULLAMMO", 
    "BUYVEHICLEWINDOW_NOTEMPTYAMMO", 
    "BUYVEHICLEWINDOW_PRICELABEL", 
    "BUYVEHICLEWINDOW_SLOTCHECKBOX", 
    "BUYVEHICLEWINDOW_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TABS_BUY", 
    "BUYVEHICLEWINDOW_TABS_TRADE", 
    "BUYVEHICLEWINDOW_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TANKMENLABEL", 
    "BUYVEHICLEWINDOW_TANKMENTOTALLABEL", 
    "BUYVEHICLEWINDOW_TITLE", 
    "BUYVEHICLEWINDOW_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_CANCELBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_ERRORMESSAGE", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_QUESTION", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_NOVEHICLES", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_SAVING", 
    "BUYVEHICLEWINDOW_TRADEIN_PRICELABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_STUDYLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TRADEIN_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_VEHICLE_CHOOSE", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING_CHOOSE", 
    "BUYVEHICLEWINDOW_WARNING", 
    "CHALLENGE_MISSIONS_ACTIVATION_CANCEL", 
    "CHALLENGE_MISSIONS_ACTIVATION_CONFIRM", 
    "CHALLENGE_MISSIONS_ACTIVATION_DESCRIPTION", 
    "CHALLENGE_MISSIONS_ACTIVATION_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_CANCEL", 
    "CHALLENGE_MISSIONS_RESTART_CONFIRM", 
    "CHALLENGE_MISSIONS_RESTART_DESCRIPTION", 
    "CHALLENGE_MISSIONS_RESTART_FREE_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_PAID_TITLE", 
    "CHALLENGE_MISSIONS_SURRENDER_CANCEL", 
    "CHALLENGE_MISSIONS_SURRENDER_CONFIRM", 
    "CHALLENGE_MISSIONS_SURRENDER_DESCRIPTION", 
    "CHALLENGE_MISSIONS_SURRENDER_TITLE", 
    "CHANGEGRAPHICS_CANCEL", 
    "CHANGEGRAPHICS_MESSAGE", 
    "CHANGEGRAPHICS_SUBMIT", 
    "CHANGEGRAPHICS_TITLE", 
    "CHANGEPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEPERIPHERY_CANCEL", 
    "CHANGEPERIPHERY_MESSAGE", 
    "CHANGEPERIPHERY_SUBMIT", 
    "CHANGEPERIPHERY_TITLE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEROAMINGPERIPHERY_CANCEL", 
    "CHANGEROAMINGPERIPHERY_MESSAGE", 
    "CHANGEROAMINGPERIPHERY_SUBMIT", 
    "CHANGEROAMINGPERIPHERY_TITLE", 
    "CLANCONFIRMJOINING_CANCEL", 
    "CLANCONFIRMJOINING_MESSAGE", 
    "CLANCONFIRMJOINING_MESSAGE_CLANEXIT", 
    "CLANCONFIRMJOINING_MESSAGE_CLANNAME", 
    "CLANCONFIRMJOINING_SUBMIT", 
    "CLANCONFIRMJOINING_TITLE", 
    "CLAN_DATA_NOT_AVAILABLE_CANCEL", 
    "CLAN_DATA_NOT_AVAILABLE_MESSAGE", 
    "CLAN_DATA_NOT_AVAILABLE_TITLE", 
    "COMMON_CANCEL", 
    "COMMON_CONFIRM_CANCEL", 
    "COMMON_CONFIRM_SUBMIT", 
    "COMMON_COST", 
    "COMMON_ERROR_CANCEL", 
    "COMMON_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALL_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALL_TITLE", 
    "CONFIRMBUYANDINSTALL_CANCEL", 
    "CONFIRMBUYANDINSTALL_DEPOTMESSAGE", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_AMOUNT", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_BODY", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDS

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/DIALOGS.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getDetailedDataObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "label", 
      "value", 
      "tooltip", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getStatistics

- Kind: method
- Signature: (targetData, isCurrentUser, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "isCurrentUser", 
      "layout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU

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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 693, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TO

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bodyParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "coeff2", 
      "valueReceiveFunction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dividend", 
      "delimiter", 
      "unavailableValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "label", 
      "data", 
      "viewType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "description", 
      "tooltip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "getValueMethod"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "description", 
      "tooltip", 
      "icon", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "_getListOfUniqueVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getListOfUniqueVehicles

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderText", 
    "_getListOfUniqueVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getListOfUniqueVehicles

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ProfileFalloutStatisticsVO__packAvgDmgData", 
    "_ProfileFalloutStatisticsVO__packAvgVictoryPointsData", 
    "_ProfileFalloutStatisticsVO__packKDR", 
    "_ProfileFalloutStatisticsVO__packMaxVictoryPoints", 
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgDmgData

- Kind: method
- Signature: (self, avgDmg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avgDmg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgVictoryPointsData

- Kind: method
- Signature: (self, avgVictoryPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avgVictoryPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packKDR

- Kind: method
- Signature: (self, kdr, kills, consumablesKills, deaths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "kdr", 
      "kills", 
      "consumablesKills", 
      "deaths"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packMaxVictoryPoints

- Kind: method
- Signature: (self, maxVictoryPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxVictoryPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt", 
    "_ProfileStatisticsBattleRoyaleVO__packAverageXP", 
    "_ProfileStatisticsBattleRoyaleVO__packAvgPosition", 
    "_ProfileStatisticsBattleRoyaleVO__packBattleCount", 
    "_ProfileStatisticsBattleRoyaleVO__packWins", 
    "_getChartsFullData", 
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "_getVehStatsByNation", 
    "_getVehStatsByPlace", 
    "_getVehStatsByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAvgPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getChartsFullData

- Kind: method
- Signature: (self, targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderText

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByNation

- Kind: method
- Signature: (self, battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByPlace

- Kind: method
- Signature: (self, battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByType

- Kind: method
- Signature: (self, battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDetailedData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO._getDetailedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VOData(clazz, params)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clazz", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VOData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VOData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData", 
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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.clazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.formatChartsData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getAvailableNationsNames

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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getChartsFullData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "levelDisabledTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getDetailedStatisticsData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "label", 
      "targetData", 
      "isCurrentUser", 
      "layout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getFortAvgLoot

- Kind: function
- Signature: (targetData, totalLootValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "totalLootValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getNationIndex

- Kind: function
- Signature: (nationOrderIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationOrderIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getStatisticsVO

- Kind: function
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "battlesType", 
      "targetData", 
      "accountDossier", 
      "isCurrentUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVOMapping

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByLevel

- Kind: function
- Signature: (battlesStats, levelDisabledTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battlesStats", 
      "levelDisabledTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByNation

- Kind: function
- Signature: (battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battlesStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByTypes

- Kind: function
- Signature: (battlesStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battlesStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.namedtuple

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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgDmgLditItemData

- Kind: function
- Signature: (avgDmg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avgDmg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgXPLditItemData

- Kind: function
- Signature: (avgExp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avgExp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.setChartDataPercentages

- Kind: function
- Signature: (chartData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chartData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getDetailedDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getListOfUniqueVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getListOfUniqueVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgDmgData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgVictoryPointsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packKDR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packMaxVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAvgPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packBattleCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packWins (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getChartsFullData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO — INHERITS → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.clazz (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.params (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → dossiers2.ui.layouts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:56Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 169 relationships.
