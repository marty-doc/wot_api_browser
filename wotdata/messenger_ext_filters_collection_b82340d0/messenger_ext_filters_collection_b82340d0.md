# messenger.ext.filters.collection runtime API

- Module: messenger.ext.filters.collection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:05Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### messenger.ext.filters.collection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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
  "attribute_count": 3, 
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
  "owner_class": "messenger.ext.filters.collection.ChinaMessageFilter"
}

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter"
}

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter"
}

### messenger.ext.filters.collection.DomainNameFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.ext.filters.collection.DomainNameFilter"
}

### messenger.ext.filters.collection.FloodFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.ext.filters.collection.FloodFilter"
}

### messenger.ext.filters.collection.FloodFilter.resetHistory

- Kind: method
- Signature: (self, contactId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.FloodFilter"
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
  "attribute_count": 3, 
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
  "owner_class": "messenger.ext.filters.collection.HtmlEscapeFilter"
}

### messenger.ext.filters.collection.IIncomingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.ext.filters.collection.IIncomingMessageFilter"
}

### messenger.ext.filters.collection.IOutgoingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.ext.filters.collection.IOutgoingMessageFilter"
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
  "callable": true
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

### messenger.ext.filters.collection.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.MessengerStorageDescriptor"
}

### messenger.ext.filters.collection.NormalizeMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "messenger.ext.filters.collection.NormalizeMessageFilter"
}

### messenger.ext.filters.collection.ObsceneLanguageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.ext.filters.collection.ObsceneLanguageFilter"
}

### messenger.ext.filters.collection.PostBattleLinksFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

### messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__reSubHandler

- Kind: method
- Signature: (cls, match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

### messenger.ext.filters.collection.PostBattleLinksFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

### messenger.ext.filters.collection.SpamFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "messenger.ext.filters.collection.SpamFilter"
}

### messenger.ext.filters.collection.UsersStorage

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

### messenger.ext.filters.collection.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

### messenger.ext.filters.collection.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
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
  "callable": true
}

### messenger.ext.filters.collection.isCurrentPlayer

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.filters.collection.normalized_unicode_trim

- Kind: function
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

- 2026-12-13T12:34:05Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 66 relationships.
