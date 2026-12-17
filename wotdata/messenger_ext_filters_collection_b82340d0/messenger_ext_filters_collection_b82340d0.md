# messenger.ext.filters.collection runtime API

- Module: messenger.ext.filters.collection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:59Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### messenger.ext.filters.collection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "ChinaMessageFilter", 
    "ColoringObsceneLanguageFilter", 
    "DomainNameFilter", 
    "FloodFilter", 
    "GUI_SETTINGS", 
    "HtmlEscapeFilter", 
    "IIncomingMessageFilter", 
    "IOutgoingMessageFilter", 
    "IS_CHINA", 
    "LOG_CURRENT_EXCEPTION", 
    "MESSAGE_FLOOD_COOLDOWN", 
    "MessengerStorageDescriptor", 
    "NormalizeMessageFilter", 
    "ObsceneLanguageFilter", 
    "PostBattleLinksFilter", 
    "SpamFilter", 
    "UsersStorage", 
    "absolute_import", 
    "g_dnDictionary", 
    "g_olDictionary", 
    "g_settings", 
    "getObsceneLanguageFilter", 
    "html", 
    "isCurrentPlayer", 
    "normalized_unicode_trim", 
    "re", 
    "sre_compile"
  ]
}

### messenger.ext.filters.collection.ChinaMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.collection.ObsceneLanguageFilter"
  ]
}

### messenger.ext.filters.collection.ChinaMessageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.ChinaMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ColoringObsceneLanguageFilter__processBadWord", 
    "filter", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter._ColoringObsceneLanguageFilter__processBadWord

- Kind: method
- Signature: (self, word)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "word"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.DomainNameFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.DomainNameFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.DomainNameFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.FloodFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "filter", 
    "resetHistory"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.FloodFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.FloodFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.FloodFilter.resetHistory

- Kind: method
- Signature: (self, contactId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.FloodFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contactId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.GUI_SETTINGS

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

### messenger.ext.filters.collection.HtmlEscapeFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.HtmlEscapeFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.HtmlEscapeFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.IIncomingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.filters.collection.IIncomingMessageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.IIncomingMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.IOutgoingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.filters.collection.IOutgoingMessageFilter.filter

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.IOutgoingMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.ext.filters.collection.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.MESSAGE_FLOOD_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.ext.filters.collection.MessengerStorageDescriptor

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

### messenger.ext.filters.collection.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.MessengerStorageDescriptor", 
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

### messenger.ext.filters.collection.NormalizeMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IOutgoingMessageFilter"
  ]
}

### messenger.ext.filters.collection.NormalizeMessageFilter.filter

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.NormalizeMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.ObsceneLanguageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.ObsceneLanguageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.ObsceneLanguageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.PostBattleLinksFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PostBattleLinksFilter__getUrl", 
    "_PostBattleLinksFilter__reSubHandler", 
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__getUrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__reSubHandler

- Kind: method
- Signature: (cls, match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "match"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.PostBattleLinksFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.SpamFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

### messenger.ext.filters.collection.SpamFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.SpamFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.UsersStorage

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

### messenger.ext.filters.collection.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage", 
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

### messenger.ext.filters.collection.g_dnDictionary

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.ext.dictionaries.DomainNameDictionary"
}

### messenger.ext.filters.collection.g_olDictionary

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_BasicOLDictionary__nonAlphaNumPattern", 
      "type": "_sre.SRE_Pattern"
    }
  ], 
  "class": "messenger.ext.dictionaries.BasicOLDictionary"
}

### messenger.ext.filters.collection.getObsceneLanguageFilter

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
    "filename": "scripts/client/messenger/ext/filters/collection.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.isCurrentPlayer

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "userID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.collection.normalized_unicode_trim

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "utf8str", 
      "length", 
      "unicodeNormalForm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "NFKC"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 198, 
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

- messenger.ext.filters.collection.ChinaMessageFilter — DECLARES_METHOD → messenger.ext.filters.collection.ChinaMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.ChinaMessageFilter — INHERITS → messenger.ext.filters.collection.ObsceneLanguageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter — DECLARES_METHOD → messenger.ext.filters.collection.ColoringObsceneLanguageFilter._ColoringObsceneLanguageFilter__processBadWord (Runtime class dictionary)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter — DECLARES_METHOD → messenger.ext.filters.collection.ColoringObsceneLanguageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.DomainNameFilter — DECLARES_METHOD → messenger.ext.filters.collection.DomainNameFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.DomainNameFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.FloodFilter — DECLARES_METHOD → messenger.ext.filters.collection.FloodFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.FloodFilter — DECLARES_METHOD → messenger.ext.filters.collection.FloodFilter.resetHistory (Runtime class dictionary)
- messenger.ext.filters.collection.FloodFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.HtmlEscapeFilter — DECLARES_METHOD → messenger.ext.filters.collection.HtmlEscapeFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.HtmlEscapeFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.IIncomingMessageFilter — DECLARES_METHOD → messenger.ext.filters.collection.IIncomingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.IIncomingMessageFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.collection.IOutgoingMessageFilter — DECLARES_METHOD → messenger.ext.filters.collection.IOutgoingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.IOutgoingMessageFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.collection.MessengerStorageDescriptor — DECLARES_METHOD → messenger.ext.filters.collection.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.filters.collection.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.filters.collection.NormalizeMessageFilter — DECLARES_METHOD → messenger.ext.filters.collection.NormalizeMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.NormalizeMessageFilter — INHERITS → messenger.ext.filters.chain.IOutgoingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.ObsceneLanguageFilter — DECLARES_METHOD → messenger.ext.filters.collection.ObsceneLanguageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.ObsceneLanguageFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.PostBattleLinksFilter — DECLARES_METHOD → messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__getUrl (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter — DECLARES_METHOD → messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__reSubHandler (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter — DECLARES_METHOD → messenger.ext.filters.collection.PostBattleLinksFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.SpamFilter — DECLARES_METHOD → messenger.ext.filters.collection.SpamFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.SpamFilter — INHERITS → messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.addUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.all (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.clear (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getCount (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getList (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.reduce (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.removeTags (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.removeUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.setUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — DECLARES_METHOD → messenger.ext.filters.collection.UsersStorage.switch (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.ext.filters.collection — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.ext.filters.collection — EXPOSES_RUNTIME_INSTANCE → messenger.ext.dictionaries.BasicOLDictionary (Instance found in module global namespace)
- messenger.ext.filters.collection — EXPOSES_RUNTIME_INSTANCE → messenger.ext.dictionaries.DomainNameDictionary (Instance found in module global namespace)
- messenger.ext.filters.collection — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.ext.filters.collection — IMPORTS → helpers.html (Runtime module namespace reference)
- messenger.ext.filters.collection — IMPORTS → re (Runtime module namespace reference)
- messenger.ext.filters.collection — IMPORTS → sre_compile (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:59Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 66 relationships.
