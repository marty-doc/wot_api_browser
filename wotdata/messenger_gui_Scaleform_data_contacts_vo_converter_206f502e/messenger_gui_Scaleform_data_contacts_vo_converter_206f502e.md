# messenger.gui.Scaleform.data.contacts_vo_converter runtime API

- Module: messenger.gui.Scaleform.data.contacts_vo_converter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:39Z
- Symbols: 310
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.contacts_vo_converter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "CONTACTS_ALIASES", 
    "CategoryConverter", 
    "ClanConverter", 
    "ContactConverter", 
    "FriendsGroupsConverter", 
    "FriendsWoGroupConverter", 
    "GroupConverter", 
    "I18N_MESSENGER", 
    "IContactsConverter", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IgnoredConverter", 
    "MessengerStorageDescriptor", 
    "OnlineOnlyCondition", 
    "OnlineTotalCondition", 
    "R", 
    "RES_ICONS", 
    "RqFriendshipConverter", 
    "TotalCondition", 
    "USER_TAG", 
    "UsersStorage", 
    "WG_GAMES", 
    "_CACHED_ICONS_TAGS", 
    "_CATEGORY_I18N_KEY", 
    "_ContactsConverter", 
    "_DEF_RULES", 
    "_FRIENDS_RULES", 
    "_GroupCondition", 
    "_IGNORED_RULES", 
    "_MUTABLE_RULE", 
    "_WOT_GAME_RESOURCE", 
    "_setMutableRule", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "escape", 
    "g_preDefinedHosts", 
    "g_settings", 
    "i18n", 
    "makeClanFullName", 
    "makeContactStatusDescription", 
    "makeHtmlString", 
    "viewvalues"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.CONTACTS_ALIASES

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

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_categoryID", 
    "_rules", 
    "_userString", 
    "getCategoryID", 
    "makeBaseVO", 
    "makeVO", 
    "setMutable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.getCategoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeBaseVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "children"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.setMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGuiID", 
    "isEmpty", 
    "setClanAbbrev"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.getGuiID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.setClanAbbrev

- Kind: method
- Signature: (self, clanAbbrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanAbbrev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter._getColors

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getColor

- Kind: method
- Signature: (cls, tags, isOnline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tags", 
      "isOnline"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getGuiResourceID

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getIcons

- Kind: method
- Signature: (cls, tags, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tags", 
      "note"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeBaseUserProps

- Kind: method
- Signature: (cls, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeIconTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key", 
      "iconPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "imgTag", 
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "contact", 
      "useBigIcons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_FriendsGroupsConverter__parentCategory", 
    "_conditionClass", 
    "_groups", 
    "_mapping", 
    "_rules", 
    "_showEmptyItem", 
    "clear", 
    "getContacts", 
    "getGroup", 
    "hasContact", 
    "hasContacts", 
    "isEmpty", 
    "makeVO", 
    "removeContact", 
    "removeGroups", 
    "setConditionClass", 
    "setContact", 
    "setGroups", 
    "setMutable", 
    "showEmptyItem", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeGroups

- Kind: method
- Signature: (self, groups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setConditionClass

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groups", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.showEmptyItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsWoGroupConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_GroupConverter__makeBaseVO", 
    "_criteria", 
    "_isOpened", 
    "_name", 
    "_parentCategory", 
    "_rules", 
    "clear", 
    "getCriteria", 
    "getGuiID", 
    "getName", 
    "makeVO", 
    "setMutable", 
    "setOpened", 
    "toggle"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter._GroupConverter__makeBaseVO

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getGuiID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setMutable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setOpened

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER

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
  

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_error

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_action

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_channel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_contact

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_limit

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_shared

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.command_success

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.currencyUpdateSelect

- Kind: method
- Signature: (cls, operationName, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.listview_emptylist

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.personalMissionText

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.server_error_user_room_creation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getContacts", 
    "hasContact", 
    "hasContacts", 
    "makeVO", 
    "removeContact", 
    "setContact"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.getContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.removeContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.setContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext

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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore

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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getGuiID"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter.getGuiID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "set", 
    "validate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.set

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.validate

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeHtmlString", 
    "_online", 
    "clear", 
    "remove", 
    "set", 
    "validate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition._makeHtmlString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.remove

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.set

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.validate

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS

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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getGuiID"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter.getGuiID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeHtmlString"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition._makeHtmlString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG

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

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage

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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage", 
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

### messenger.gui.Scaleform.data.contacts_vo_converter.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_condition", 
    "_contacts", 
    "_converter", 
    "_makeContactVO", 
    "_matchPattern", 
    "_parent", 
    "_showEmptyItem", 
    "clear", 
    "getContacts", 
    "hasContact", 
    "hasContacts", 
    "isEmpty", 
    "makeEmptyRow", 
    "makeVO", 
    "removeContact", 
    "setConditionClass", 
    "setContact", 
    "showEmptyItem"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._makeContactVO

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._matchPattern

- Kind: method
- Signature: (self, pattern, contacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pattern", 
      "contacts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.getContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeEmptyRow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "parent", 
      "isVisible", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.removeContact

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setConditionClass

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setContact

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.showEmptyItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._DEF_RULES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.data.contacts_vo_converter._FRIENDS_RULES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_allIDs", 
    "_htmlString", 
    "_makeHtmlString", 
    "clear", 
    "empty", 
    "exists", 
    "getHtmlString", 
    "remove", 
    "set", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition._makeHtmlString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.exists

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.getHtmlString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.remove

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.set

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.validate

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter._IGNORED_RULES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.data.contacts_vo_converter._MUTABLE_RULE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.data.contacts_vo_converter._WOT_GAME_RESOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BUSY", 
    "BUSY_BLIND", 
    "ONLINE", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.contacts_vo_converter._setMutableRule

- Kind: function
- Signature: (rules, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rules", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.escape

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/html/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.g_preDefinedHosts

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

### messenger.gui.Scaleform.data.contacts_vo_converter.makeClanFullName

- Kind: function
- Signature: (clanAbbrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clanAbbrev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.makeContactStatusDescription

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isOnline", 
      "tags", 
      "clientInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.contacts_vo_converter.makeHtmlString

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

### messenger.gui.Scaleform.data.contacts_vo_converter.viewvalues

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

- messenger.gui.Scaleform.data.contacts_vo_converter.CONTACTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.getCategoryID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeBaseVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.setClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter._getColors (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getGuiResourceID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getIcons (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeIconTag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setConditionClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsWoGroupConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter._GroupConverter__makeBaseVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setOpened (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.toggle (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.update (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — DECLARES_PROPERTY → messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.remove (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterNation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLevelIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMapPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getResource (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._makeContactVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._matchPattern (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeEmptyRow (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setConditionClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter — INHERITS → messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.empty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.exists (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.getHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.remove (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — DECLARES_METHOD → messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter._WOT_GAME_RESOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- messenger.gui.Scaleform.data.contacts_vo_converter — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_vo_converter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_vo_converter — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:39Z | runtime_introspection | Read-only REPL inventory: 310 symbols and 301 relationships.
