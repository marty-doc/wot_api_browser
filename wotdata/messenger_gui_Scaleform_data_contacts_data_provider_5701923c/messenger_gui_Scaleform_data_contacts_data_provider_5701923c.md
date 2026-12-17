# messenger.gui.Scaleform.data.contacts_data_provider runtime API

- Module: messenger.gui.Scaleform.data.contacts_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:38Z
- Symbols: 221
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.contacts_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CONTACTS_ALIASES", 
    "ContactsDataProvider", 
    "DAAPIDataProvider", 
    "Event", 
    "ISettingsCore", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "UserTagsFindCriteria", 
    "UsersStorage", 
    "_ACTION_ID", 
    "_Category", 
    "_ContactsCategories", 
    "_ContactsCriteria", 
    "_FormationCategory", 
    "_FriendsCategory", 
    "_OpenedTreeCreator", 
    "_OthersCategory", 
    "_TAG", 
    "_vo_converter", 
    "absolute_import", 
    "dependency", 
    "g_messengerEvents", 
    "lfilter", 
    "re", 
    "viewvalues"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider.CONTACTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_ContactsDataProvider__me_onClanMembersListChanged", 
    "_ContactsDataProvider__me_onEmptyGroupsChanged", 
    "_ContactsDataProvider__me_onFriendshipRequestsAdded", 
    "_ContactsDataProvider__me_onFriendshipRequestsUpdated", 
    "_ContactsDataProvider__me_onNotesListReceived", 
    "_ContactsDataProvider__me_onUserActionReceived", 
    "_ContactsDataProvider__me_onUserStatusUpdated", 
    "_ContactsDataProvider__me_onUsersListReceived", 
    "_ContactsDataProvider__onSettingsChanged", 
    "_ContactsDataProvider__setEmpty", 
    "_ContactsDataProvider__updateCollection", 
    "_ContactsDataProvider__updateContacts", 
    "_dispose", 
    "addContactsListeners", 
    "buildList", 
    "collection", 
    "emptyItem", 
    "getContactsList", 
    "hasDisplayingContacts", 
    "isEmpty", 
    "pyRequestItemRange", 
    "removeContactsListeners", 
    "setFormationsVisible", 
    "setFriendsGroupMutable", 
    "setFriendsVisible", 
    "setOnlineMode", 
    "setOthersVisible", 
    "setSearchFilter", 
    "setShowEmptyGroups", 
    "settingsCore", 
    "toggleGroup", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged

- Kind: method
- Signature: (self, include, exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__setEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__updateCollection

- Kind: method
- Signature: (self, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__updateContacts

- Kind: method
- Signature: (self, actionID, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.addContactsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.getContactsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.hasDisplayingContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.removeContactsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFormationsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFriendsGroupMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFriendsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setOnlineMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setOthersVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setSearchFilter

- Kind: method
- Signature: (self, searchCriteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "searchCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setShowEmptyGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.toggleGroup

- Kind: method
- Signature: (self, categoryID, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "categoryID", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_dispose", 
    "buildList", 
    "clearItemWrapper", 
    "collection", 
    "emptyItem", 
    "lengthHandler", 
    "pyLength", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "refresh", 
    "requestItemAtHandler", 
    "requestItemRangeHandler", 
    "setItemWrapper"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.buildList

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.clearItemWrapper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider"
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.lengthHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.requestItemRangeHandler

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.setItemWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "violatorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accAttrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/PlayerCtxStorage.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addTags", 
    "filter", 
    "removeTags"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.OnlineFindCriteria"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.addTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_avoid", 
    "_converter", 
    "_forced", 
    "_visible", 
    "addContact", 
    "changeGroups", 
    "clear", 
    "getContactsDict", 
    "getData", 
    "getGroups", 
    "getID", 
    "getTags", 
    "hasContacts", 
    "isAvoid", 
    "isEmpty", 
    "isVisible", 
    "removeContact", 
    "setAction", 
    "setGroupsMutable", 
    "setOnlineMode", 
    "setStatus", 
    "setVisible", 
    "showEmptyItem", 
    "toggleGroup", 
    "updateContact"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.addContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.changeGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.getContactsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.getData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.isAvoid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.removeContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.setAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.setGroupsMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.setOnlineMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.setStatus

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.setVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.showEmptyItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.toggleGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._Category.updateContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._Category", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ContactsCategories__hasOtherCategory", 
    "_cache", 
    "_categories", 
    "_iterCategories", 
    "_onlineMode", 
    "_pattern", 
    "addContact", 
    "applySearchFilter", 
    "changeGroups", 
    "clear", 
    "findCategory", 
    "getContactsList", 
    "getCriteria", 
    "getData", 
    "isEmpty", 
    "setAction", 
    "setOnlineMode", 
    "setStatus", 
    "setVisible", 
    "showOthersCategory", 
    "toggleGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories._ContactsCategories__hasOtherCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories._iterCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.addContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.applySearchFilter

- Kind: method
- Signature: (self, searchCriteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "searchCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.changeGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "categoryID", 
      "include", 
      "exclude", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.findCategory

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getContactsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getCriteria

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setOnlineMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setStatus

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setVisible

- Kind: method
- Signature: (self, categoryID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "categoryID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.showOthersCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.toggleGroup

- Kind: method
- Signature: (self, categoryID, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "categoryID", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_FormationCategory__parentItemData", 
    "_clan", 
    "_getIterator", 
    "addContact", 
    "clear", 
    "getContactsDict", 
    "getGroups", 
    "getTags", 
    "hasContacts", 
    "isEmpty", 
    "playerCtx", 
    "removeContact", 
    "setOnlineMode", 
    "toggleGroup", 
    "updateClanAbbrev", 
    "updateContact"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_data_provider._Category"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory._getIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.addContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getContactsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.removeContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.setOnlineMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.toggleGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.updateClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.updateContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_FriendsCategory__currentParent", 
    "_FriendsCategory__showEmptyItems", 
    "_groups", 
    "_woGroup", 
    "addContact", 
    "changeGroups", 
    "clear", 
    "getContactsDict", 
    "getGroups", 
    "getTags", 
    "hasContacts", 
    "isEmpty", 
    "removeContact", 
    "setAction", 
    "setGroupsMutable", 
    "setOnlineMode", 
    "showEmptyItem", 
    "toggleGroup", 
    "updateContact"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_data_provider._Category"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.addContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.changeGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "include", 
      "exclude", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getContactsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.removeContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setGroupsMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setOnlineMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.showEmptyItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.toggleGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.updateContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_OpenedTreeCreator__openTree", 
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator._OpenedTreeCreator__openTree

- Kind: method
- Signature: (self, targetTreeItem, parent, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetTreeItem", 
      "parent", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator.build

- Kind: method
- Signature: (self, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ignored", 
    "_iterGroups", 
    "_pending", 
    "addContact", 
    "clear", 
    "getGroups", 
    "getTags", 
    "hasContacts", 
    "isEmpty", 
    "removeContact", 
    "setAction", 
    "toggleGroup", 
    "updateContact"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_data_provider._Category"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory._iterGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.addContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.removeContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.setAction

- Kind: method
- Signature: (self, actionID, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.toggleGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.updateContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_data_provider.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_data_provider._TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### messenger.gui.Scaleform.data.contacts_data_provider.viewvalues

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
    "first_line": 296, 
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

- messenger.gui.Scaleform.data.contacts_data_provider.CONTACTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__onSettingsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__setEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__updateCollection (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._ContactsDataProvider__updateContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.addContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.getContactsList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.pyRequestItemRange (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.removeContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFormationsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFriendsGroupMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setFriendsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setOthersVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setSearchFilter (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.setShowEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ContactsDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.clearItemWrapper (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.lengthHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyLength (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.refresh (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.requestItemAtHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.requestItemRangeHandler (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.setItemWrapper (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.DAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_data_provider.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.addTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.filter (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UserTagsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.OnlineFindCriteria (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.addContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.changeGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.getContactsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.getData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.getID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.getTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.isAvoid (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.isVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.setAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.setGroupsMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.setStatus (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.setVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._Category.updateContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._Category — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories._ContactsCategories__hasOtherCategory (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories._iterCategories (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.addContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.applySearchFilter (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.changeGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.findCategory (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getContactsList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.getData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setStatus (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.setVisible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.showOthersCategory (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria.filter (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._ContactsCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory._getIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.addContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getContactsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.getTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.updateClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory.updateContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FormationCategory — INHERITS → messenger.gui.Scaleform.data.contacts_data_provider._Category (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.addContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.changeGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getContactsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.getTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setGroupsMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory.updateContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._FriendsCategory — INHERITS → messenger.gui.Scaleform.data.contacts_data_provider._Category (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator._OpenedTreeCreator__openTree (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator.build (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OpenedTreeCreator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory._iterGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.addContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.getTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.setAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory.updateContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._OthersCategory — INHERITS → messenger.gui.Scaleform.data.contacts_data_provider._Category (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider._TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterSharedTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_data_provider._TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_data_provider._TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_data_provider — IMPORTS → Event (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_data_provider — IMPORTS → messenger.gui.Scaleform.data.contacts_vo_converter (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_data_provider — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:38Z | runtime_introspection | Read-only REPL inventory: 221 symbols and 222 relationships.
