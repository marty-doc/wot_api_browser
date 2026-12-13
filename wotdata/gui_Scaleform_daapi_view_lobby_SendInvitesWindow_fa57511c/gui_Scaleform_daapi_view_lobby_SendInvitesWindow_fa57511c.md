# gui.Scaleform.daapi.view.lobby.SendInvitesWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.SendInvitesWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:41Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CONTACTS_ALIASES", 
    "CTRL_ENTITY_TYPE", 
    "ContactConverter", 
    "ContactsTreeComponent", 
    "DIALOGS", 
    "EVENT_BUS_SCOPE", 
    "ISearchHandler", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "REQUEST_TYPE", 
    "SendInvitesCtx", 
    "SendInvitesWindow", 
    "SendInvitesWindowMeta", 
    "SystemMessages", 
    "UsersStorage", 
    "absolute_import", 
    "events", 
    "g_messengerEvents", 
    "i18n", 
    "prbDispatcherProperty", 
    "prbEntityProperty"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.CONTACTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "CAN_MOVE_TO_FRIENDS_GROUPS_IDS", 
    "CLAN_GROUP_RESERVED_ID", 
    "CONTACTS_LIST_GROUP_CATEGORY_LINKAGE", 
    "CONTACTS_LIST_MAIN_CATEGORY_LINKAGE", 
    "CONTACTS_LIST_USER_ROSTER_ITEM_RENDERER_LINKAGE", 
    "CONTACTS_MENAGE_MESSAGES_GROUP", 
    "CONTACTS_MENAGE_MESSAGES_NORMALLY", 
    "CONTACTS_POPOVER", 
    "CONTACTS_SETTINGS_VIEW_ALIAS", 
    "CONTACTS_SETTINGS_VIEW_LINKAGE", 
    "CONTACTS_TREE", 
    "CONTACT_CREATE_NOTE_VIEW_ALIAS", 
    "CONTACT_EDIT_NOTE_VIEW_ALIAS", 
    "CONTACT_NOTE_MANAGE_LINKAGE", 
    "FIND_CONTACT_VIEW_ALIAS", 
    "FIND_CONTACT_VIEW_LINKAGE", 
    "GROUP_CAN_BE_MANAGED", 
    "GROUP_CREATE_VIEW_ALIAS", 
    "GROUP_DELETE_VIEW_ALIAS", 
    "GROUP_DELETE_VIEW_LINKAGE", 
    "GROUP_FORMATIONS_CATEGORY_ID", 
    "GROUP_FRIENDS_CATEGORY_ID", 
    "GROUP_IS_DROP_ALLOWED", 
    "GROUP_IS_RESIZABLE", 
    "GROUP_MANAGE_VIEW_LINKAGE", 
    "GROUP_OTHER_CATEGORY_ID", 
    "GROUP_RENAME_VIEW_ALIAS", 
    "IGNORED_GROUP_RESERVED_ID", 
    "PENDING_FRIENDS_GROUP_RESERVED_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_colors", 
    "_getColors", 
    "getColor", 
    "getGuiResourceID", 
    "getIcons", 
    "lobbyContext", 
    "makeBaseUserProps", 
    "makeIconTag", 
    "makeVO", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter._getColors

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getColor

- Kind: method
- Signature: (cls, tags, isOnline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getGuiResourceID

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getIcons

- Kind: method
- Signature: (cls, tags, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeBaseUserProps

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeIconTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LIST_EMPTY_STATE", 
    "_ContactsTreeComponent__onTotalStatusChanged", 
    "_dispose", 
    "_populate", 
    "_setSearchInfo", 
    "_updateListState", 
    "getMainDP", 
    "hasDisplayingContacts", 
    "onGroupSelected", 
    "searchLocalContact", 
    "showContacts"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ContactsTreeComponentMeta.ContactsTreeComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._setSearchInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._updateListState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.getMainDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.hasDisplayingContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.onGroupSelected

- Kind: method
- Signature: (self, mainGroup, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.searchLocalContact

- Kind: method
- Signature: (self, flt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.showContacts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1126, 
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

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onSearchComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getDatabaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_SendInvitesWindow__onTreeListStateChanged", 
    "_SendInvitesWindow__onUserDataChanged", 
    "_SendInvitesWindow__onUserStatusUpdated", 
    "_dispose", 
    "_finiCooldown", 
    "_getTitle", 
    "_handleSetCoolDown", 
    "_initCooldown", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "getAllAvailableContacts", 
    "onWindowClose", 
    "prbDispatcher", 
    "prbEntity", 
    "pyTree", 
    "sendInvites", 
    "setOnlineFlag", 
    "showError", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
    "messenger.proto.interfaces.ISearchHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onTreeListStateChanged

- Kind: method
- Signature: (self, state, isEmpty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserDataChanged

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._finiCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._handleSetCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._initCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.getAllAvailableContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.pyTree

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.setOnlineFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.showError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableDescriptionS", 
    "as_enableMassSendS", 
    "as_onContactUpdatedS", 
    "as_onListStateChangedS", 
    "as_onReceiveSendInvitesCooldownS", 
    "as_setDefaultOnlineFlagS", 
    "as_setInvalidUserTagsS", 
    "as_setWindowTitleS", 
    "getAllAvailableContacts", 
    "sendInvites", 
    "setOnlineFlag", 
    "showError"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_enableDescriptionS

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_enableMassSendS

- Kind: method
- Signature: (self, isEnabled, addAllTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onContactUpdatedS

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onListStateChangedS

- Kind: method
- Signature: (self, isEmpty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onReceiveSendInvitesCooldownS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setDefaultOnlineFlagS

- Kind: method
- Signature: (self, onlineFlag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setInvalidUserTagsS

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.getAllAvailableContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.setOnlineFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.showError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.SendInvitesWindow.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.CONTACTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter._getColors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getGuiResourceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.getIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeIconTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter.makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._setSearchInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent._updateListState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.getMainDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.hasDisplayingContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.onGroupSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.searchLocalContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent.showContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ContactsTreeComponent — INHERITS → gui.Scaleform.daapi.view.meta.ContactsTreeComponentMeta.ContactsTreeComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onSearchComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler.onSearchFailed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.ISearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_enableDescriptionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_enableMassSendS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onContactUpdatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onListStateChangedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_onReceiveSendInvitesCooldownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setDefaultOnlineFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setInvalidUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.getAllAvailableContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.sendInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.setOnlineFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta.showError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onTreeListStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._SendInvitesWindow__onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._finiCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._initCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.getAllAvailableContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.sendInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.setOnlineFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.showError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow.pyTree (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — INHERITS → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.SendInvitesWindow — INHERITS → messenger.proto.interfaces.ISearchHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.SendInvitesWindow — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:41Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 105 relationships.
