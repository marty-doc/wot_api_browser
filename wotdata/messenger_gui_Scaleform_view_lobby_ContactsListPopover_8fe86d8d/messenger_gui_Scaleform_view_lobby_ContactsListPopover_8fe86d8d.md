# messenger.gui.Scaleform.view.lobby.ContactsListPopover runtime API

- Module: messenger.gui.Scaleform.view.lobby.ContactsListPopover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:17Z
- Symbols: 198
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.ContactsListPopover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "CONTACTS", 
    "CONTACTS_ALIASES", 
    "ContactsCMListener", 
    "ContactsListPopover", 
    "ContactsListPopoverMeta", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "R", 
    "UsersStorage", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "long", 
    "normalizeGroupId", 
    "proto_getter", 
    "viewitems"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS_ALIASES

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

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRemoveGroup", 
    "startListenContextMenu", 
    "stopListenContextMenu"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onCreateContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onRemoveGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.startListenContextMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.stopListenContextMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ContactsListPopover__moveToFriendProcess", 
    "_ContactsListPopover__moveToGroupProcess", 
    "_ContactsListPopover__onEmptyGroupsChanged", 
    "_ContactsListPopover__onGroupToggled", 
    "_ContactsListPopover__onPluginConnected", 
    "_ContactsListPopover__onPluginDisconnected", 
    "_ContactsListPopover__onSettingsChanged", 
    "_dispose", 
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRegisterFlashComponent", 
    "_onRemoveGroup", 
    "_populate", 
    "addToFriends", 
    "addToIgnored", 
    "as_showWaitingS", 
    "changeGroup", 
    "copyIntoGroup", 
    "getContactListSettings", 
    "isEnabledInRoaming", 
    "lobbyContext", 
    "onWindowClose", 
    "proto", 
    "pyTree", 
    "settingsCore", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta", 
    "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToFriendProcess

- Kind: method
- Signature: (self, dbID, contactName, targetGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToGroupProcess

- Kind: method
- Signature: (self, dbID, targetGroupId, excludeGroupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onEmptyGroupsChanged

- Kind: method
- Signature: (self, include, exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onGroupToggled

- Kind: method
- Signature: (self, categoryID, groupName, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginConnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginDisconnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onCreateContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditContactNote

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRemoveGroup

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToFriends

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToIgnored

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.as_showWaitingS

- Kind: method
- Signature: (self, msg, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.changeGroup

- Kind: method
- Signature: (self, dbId, contactName, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.copyIntoGroup

- Kind: method
- Signature: (self, contactDbId, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.getContactListSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.isEnabledInRoaming

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.pyTree

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "addToFriends", 
    "addToIgnored", 
    "as_createContactNoteS", 
    "as_editContactNoteS", 
    "as_editGroupS", 
    "as_removeGroupS", 
    "as_setInitInfoS", 
    "changeGroup", 
    "copyIntoGroup", 
    "isEnabledInRoaming"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToFriends

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToIgnored

- Kind: method
- Signature: (self, uid, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_createContactNoteS

- Kind: method
- Signature: (self, userName, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editContactNoteS

- Kind: method
- Signature: (self, userName, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editGroupS

- Kind: method
- Signature: (self, targetGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_removeGroupS

- Kind: method
- Signature: (self, targetGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_setInitInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.changeGroup

- Kind: method
- Signature: (self, dbId, contactName, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.copyIntoGroup

- Kind: method
- Signature: (self, contactDbId, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.isEnabledInRoaming

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage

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

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.normalizeGroupId

- Kind: function
- Signature: (itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._getValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readUserSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._setValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearCache (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.completeVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.convert (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefaults (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotificationDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isCleanPC (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.rebindKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.startListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.stopListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_createContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_removeGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_setInitInfoS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToFriendProcess (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToGroupProcess (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onEmptyGroupsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onGroupToggled (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginConnected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginDisconnected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onSettingsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.as_showWaitingS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.getContactListSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.pyTree (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — INHERITS → messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover — INHERITS → messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.update (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:17Z | runtime_introspection | Read-only REPL inventory: 198 symbols and 195 relationships.
