# messenger.gui.Scaleform.view.lobby.ContactsTreeComponent runtime API

- Module: messenger.gui.Scaleform.view.lobby.ContactsTreeComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:05Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_CHARS_LENGTH", 
    "ACCOUNT_NAME_MIN_CHARS_LENGTH", 
    "ContactsDataProvider", 
    "ContactsTreeComponent", 
    "ContactsTreeComponentMeta", 
    "Event", 
    "MESSENGER", 
    "absolute_import", 
    "makeString", 
    "normalizeGroupId"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ACCOUNT_NAME_MAX_CHARS_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ACCOUNT_NAME_MIN_CHARS_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider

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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged

- Kind: method
- Signature: (self, include, exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated

- Kind: method
- Signature: (self, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__setEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateCollection

- Kind: method
- Signature: (self, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateContacts

- Kind: method
- Signature: (self, actionID, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.addContactsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.getContactsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.hasDisplayingContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.removeContactsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFormationsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsGroupMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOnlineMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOthersVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setSearchFilter

- Kind: method
- Signature: (self, searchCriteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setShowEmptyGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.toggleGroup

- Kind: method
- Signature: (self, categoryID, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider", 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._setSearchInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._updateListState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.getMainDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.hasDisplayingContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.onGroupSelected

- Kind: method
- Signature: (self, mainGroup, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mainGroup", 
      "groupData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.searchLocalContact

- Kind: method
- Signature: (self, flt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.showContacts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "onlineMode", 
      "showVisibleOthers", 
      "showFriends", 
      "showEmptyGroups", 
      "showGroupMenu"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getMainDPS", 
    "as_setInitDataS", 
    "as_updateInfoMessageS", 
    "hasDisplayingContacts", 
    "onGroupSelected", 
    "searchLocalContact"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_getMainDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_setInitDataS

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_updateInfoMessageS

- Kind: method
- Signature: (self, enableSearchInput, title, message, warn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "enableSearchInput", 
      "title", 
      "message", 
      "warn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.hasDisplayingContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.onGroupSelected

- Kind: method
- Signature: (self, mainGroup, groupData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mainGroup", 
      "groupData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.searchLocalContact

- Kind: method
- Signature: (self, flt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flt"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ContactsTreeComponentMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1324, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
  

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "operationName", 
      "currencyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MESSENGER.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.makeString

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

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.normalizeGroupId

- Kind: function
- Signature: (itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/__init__.py", 
    "first_line": 19, 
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

- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__onSettingsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__setEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateCollection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.addContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.getContactsList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.pyRequestItemRange (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.removeContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFormationsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsGroupMutable (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOthersVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setSearchFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setShowEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_getMainDPS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_setInitDataS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_updateInfoMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.onGroupSelected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.searchLocalContact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._setSearchInfo (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._updateListState (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.getMainDP (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.onGroupSelected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.searchLocalContact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.showContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent — INHERITS → gui.Scaleform.daapi.view.meta.ContactsTreeComponentMeta.ContactsTreeComponentMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:05Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 63 relationships.
