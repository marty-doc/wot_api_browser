# messenger.proto.xmpp.extensions.chat runtime API

- Module: messenger.proto.xmpp.extensions.chat
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:31Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.extensions.chat

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "CHAT_STATE", 
    "ChatHistoryQuery", 
    "ChatMessage", 
    "ChatMessageHandler", 
    "ChatMessageHolder", 
    "ChatStateExtension", 
    "DataForm", 
    "DelayExtension", 
    "Field", 
    "GetChatHistoryQuery", 
    "IQHandler", 
    "IQ_TYPE", 
    "LOG_CURRENT_EXCEPTION", 
    "MESSAGE_TYPE_ATTR", 
    "MUCEntryQuery", 
    "MUCLeaveQuery", 
    "MessageHandler", 
    "MessageIDExtension", 
    "MessageQuery", 
    "MessageWgSharedExtension", 
    "OwnerConfigurationForm", 
    "OwnerConfigurationFormHandler", 
    "OwnerConfigurationFormQuery", 
    "OwnerConfigurationFormSet", 
    "PRESENCE", 
    "PresenceQuery", 
    "PrivateHistoryItem", 
    "PyExtension", 
    "PyHandler", 
    "PyQuery", 
    "UserRoomConfigurationFormSet", 
    "WgSharedExtension", 
    "_MessageCustomExtension", 
    "_MucPrivilegesExtension", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "calendar", 
    "datetime", 
    "json", 
    "time"
  ]
}

### messenger.proto.xmpp.extensions.chat.CHAT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE", 
    "COMPOSING", 
    "GONE", 
    "INACTIVE", 
    "PAUSED", 
    "RANGE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatHistoryQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "accountAffiliation", 
    "accountDBID", 
    "accountName", 
    "accountRole", 
    "body", 
    "isFinalInHistory", 
    "isHistory", 
    "requestID", 
    "sentAt", 
    "state", 
    "uuid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatMessage.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatMessage"
}

### messenger.proto.xmpp.extensions.chat.ChatMessageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.chat.MessageHandler"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatMessageHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.MessageQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatStateExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getXPath", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

### messenger.proto.xmpp.extensions.chat.DataForm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.DataForm.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

### messenger.proto.xmpp.extensions.chat.DataForm.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

### messenger.proto.xmpp.extensions.chat.DataForm.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

### messenger.proto.xmpp.extensions.chat.DelayExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.DelayExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DelayExtension"
}

### messenger.proto.xmpp.extensions.chat.DelayExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DelayExtension"
}

### messenger.proto.xmpp.extensions.chat.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Field(type, var, value)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "type", 
    "value", 
    "var"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.extensions.chat.Field._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.Field._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Field object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.Field._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Field object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.Field.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.Field.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.Field.var

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

### messenger.proto.xmpp.extensions.chat.GetChatHistoryQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.IQHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.chat.IQHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.IQHandler"
}

### messenger.proto.xmpp.extensions.chat.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.extensions.chat.MESSAGE_TYPE_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "NORMAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.MUCEntryQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.MUCLeaveQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.MessageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_typeAttr", 
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

### messenger.proto.xmpp.extensions.chat.MessageHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageHandler"
}

### messenger.proto.xmpp.extensions.chat.MessageIDExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.MessageIDExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageIDExtension"
}

### messenger.proto.xmpp.extensions.chat.MessageIDExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageIDExtension"
}

### messenger.proto.xmpp.extensions.chat.MessageQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_body", 
    "getBody"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.MessageQuery.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageQuery"
}

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.wg_items.WgSharedExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension"
}

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension"
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm"
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm"
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQHandler"
  ]
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getStatus", 
    "isMucNsUsed", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.isMucNsUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setArenaGuiLabel

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setGameServerHost

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrID

- Kind: method
- Signature: (self, igrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrRoomID

- Kind: method
- Signature: (self, igrRoomID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PrivateHistoryItem"
}

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PrivateHistoryItem"
}

### messenger.proto.xmpp.extensions.chat.PyExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_addChildToXPath", 
    "_addSuffixToXPath", 
    "_attributes", 
    "_children", 
    "_getChildData", 
    "_getChildTags", 
    "_getXPathAttr", 
    "_makeAttributesString", 
    "_makeChildrenString", 
    "_name", 
    "clear", 
    "getCData", 
    "getChild", 
    "getChildCount", 
    "getDefaultData", 
    "getName", 
    "getTag", 
    "getXPath", 
    "getXmlNs", 
    "parseTag", 
    "setAttribute", 
    "setChild", 
    "setXmlNs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.PyExtension._addChildToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._addSuffixToXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._getChildData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._getChildTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._getXPathAttr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._makeAttributesString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension._makeChildrenString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getCData

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getChild

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getChildCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getXPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.getXmlNs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.setAttribute

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.setChild

- Kind: method
- Signature: (self, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyExtension.setXmlNs

- Kind: method
- Signature: (self, ns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

### messenger.proto.xmpp.extensions.chat.PyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ext", 
    "clear", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.PyHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

### messenger.proto.xmpp.extensions.chat.PyHandler.getFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

### messenger.proto.xmpp.extensions.chat.PyHandler.handleTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

### messenger.proto.xmpp.extensions.chat.PyQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ext", 
    "_to", 
    "_type", 
    "getTag", 
    "getTo", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.PyQuery.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

### messenger.proto.xmpp.extensions.chat.PyQuery.getTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

### messenger.proto.xmpp.extensions.chat.PyQuery.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

### messenger.proto.xmpp.extensions.chat.UserRoomConfigurationFormSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet"
  ]
}

### messenger.proto.xmpp.extensions.chat.WgSharedExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.getTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MessageCustomExtension"
}

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MessageCustomExtension"
}

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.getDefaultData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension"
}

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.parseTag

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension"
}

### messenger.proto.xmpp.extensions.chat._NS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BLOCKING_CMD", 
    "CHAT_STATES", 
    "DATA_FORMS", 
    "DELAY", 
    "DISCO_INFO", 
    "DISCO_ITEMS", 
    "MUC_OWNER", 
    "PING", 
    "RESULT_SET_MANAGEMENT", 
    "STANZA_ERROR", 
    "WG_CLIENT", 
    "WG_DISCO_ITEMS", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_ROOMS", 
    "WG_PRIVATE_HISTORY", 
    "WG_SPA_RESOLVER", 
    "WG_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat._TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_LIST", 
    "CREATED_BY", 
    "CRITERION", 
    "DELAY", 
    "ERROR", 
    "FEATURE", 
    "FIELD", 
    "FILTER", 
    "IDENTITY", 
    "ITEM", 
    "LIST", 
    "MESSAGE", 
    "PING", 
    "QUERY", 
    "SET", 
    "UNBLOCK_ITEM", 
    "VALUE", 
    "WG_CLIENT", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_PRIVILEGES", 
    "WG_NICKNAME_PREFIX_SEARCH", 
    "WG_PRIVATE_HISTORY", 
    "X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.extensions.chat.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.extensions.chat.CHAT_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatHistoryQuery — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatMessageHandler — INHERITS → messenger.proto.xmpp.extensions.chat.MessageHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatMessageHolder — INHERITS → messenger.proto.xmpp.extensions.shared_queries.MessageQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatMessage — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.ChatStateExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.ChatStateExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.ChatStateExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.DataForm — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.DataForm.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DataForm — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.DataForm.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DataForm — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.DataForm.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DataForm — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.DelayExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.DelayExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DelayExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.DelayExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DelayExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.Field._asdict (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.Field._make (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.Field._replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.chat.Field.type (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.chat.Field.value (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.Field — DECLARES_PROPERTY → messenger.proto.xmpp.extensions.chat.Field.var (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.Field — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.GetChatHistoryQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.IQHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.IQHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MESSAGE_TYPE_ATTR — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MUCEntryQuery — INHERITS → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MUCLeaveQuery — INHERITS → messenger.proto.xmpp.extensions.shared_queries.PresenceQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageHandler — INHERITS → messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageIDExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageIDExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageQuery.getBody (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension — INHERITS → messenger.proto.xmpp.extensions.wg_items.WgSharedExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormHandler — INHERITS → messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.isMucNsUsed (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyQuery — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyQuery — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.UserRoomConfigurationFormSet — INHERITS → messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.WgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.WgSharedExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat.WgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat._MessageCustomExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat._MessageCustomExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension — DECLARES_METHOD → messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension — INHERITS → messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._NS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.datetime — INHERITS → datetime.date (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat — IMPORTS → calendar (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.chat — IMPORTS → json (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.chat — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:31Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 104 relationships.
