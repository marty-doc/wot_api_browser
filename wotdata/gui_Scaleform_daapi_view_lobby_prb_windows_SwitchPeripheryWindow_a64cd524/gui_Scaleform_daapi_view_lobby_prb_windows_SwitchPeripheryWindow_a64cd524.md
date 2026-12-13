# gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:30Z
- Symbols: 183
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BUTTON_LINKAGES", 
    "DIALOGS", 
    "DialogsInterface", 
    "GUI_SETTINGS", 
    "IConnectionManager", 
    "IReloginController", 
    "LOG_DEBUG", 
    "Notifiable", 
    "REQUEST_RATE", 
    "RES_ICONS", 
    "ServersDataProvider", 
    "SimpleNotifier", 
    "SwitchPeripheryWindow", 
    "SwitchPeripheryWindowMeta", 
    "TEXT_ALIGN", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "g_preDefinedHosts", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.BUTTON_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS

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

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS.vehicleselldialog_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.REQUEST_RATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Kind: method
- Signature: (incomeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__clearLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Kind: method
- Signature: (self, pingStatus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.buildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.isColorBlind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.resetSelectedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.setSelectedID

- Kind: method
- Signature: (self, sid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BTN_WIDTH", 
    "_CLOSE_BTN_ACTION", 
    "_SWITCH_BTN_ACTION", 
    "_SwitchPeripheryWindow__onServersUpdate", 
    "_SwitchPeripheryWindow__relogin", 
    "_dispose", 
    "_populate", 
    "_updateServersList", 
    "connectionMgr", 
    "onBtnClick", 
    "onDropDownOpened", 
    "onWindowClose", 
    "relogin", 
    "requestForChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._SwitchPeripheryWindow__onServersUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._SwitchPeripheryWindow__relogin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._updateServersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onBtnClick

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onDropDownOpened

- Kind: method
- Signature: (self, opened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.requestForChange

- Kind: method
- Signature: (self, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getServersDPS", 
    "as_setSelectedIndexS", 
    "as_setServerParamsS", 
    "onDropDownOpened", 
    "requestForChange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_getServersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_setSelectedIndexS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_setServerParamsS

- Kind: method
- Signature: (self, label, showDropDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.onDropDownOpened

- Kind: method
- Signature: (self, opened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.requestForChange

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.TEXT_ALIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CENTER", 
    "LEFT", 
    "RIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.BUTTON_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.DIALOGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.addNotificator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.addNotificators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.clearNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.startNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable.stopNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.REQUEST_RATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.ServersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_setSelectedIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.as_setServerParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.onDropDownOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta.requestForChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindowMeta — INHERITS → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._SwitchPeripheryWindow__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._SwitchPeripheryWindow__relogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow._updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onDropDownOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow.requestForChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — INHERITS → gui.Scaleform.daapi.view.meta.SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.SwitchPeripheryWindow — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow.TEXT_ALIGN — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.SwitchPeripheryWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:30Z | runtime_introspection | Read-only REPL inventory: 183 symbols and 184 relationships.
