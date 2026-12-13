# messenger.proto runtime API

- Module: messenger.proto
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:20Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### messenger.proto

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BWProtoPlugin", 
    "BWProtoPlugin_chat2", 
    "BWServerSettings", 
    "BWServerSettings_chat2", 
    "IProtoPlugin", 
    "MigrationPlugin", 
    "MigrationServerSettings", 
    "PROTO_TYPE", 
    "PROTO_TYPE_NAMES", 
    "ProtoPluginsDecorator", 
    "ROPropertyMeta", 
    "ServerSettings", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppPlugin", 
    "XmppServerSettings", 
    "_SUPPORTED_PROTO_PLUGINS", 
    "_SUPPORTED_PROTO_SETTINGS", 
    "_proto_type_getter", 
    "absolute_import", 
    "bw", 
    "bw_chat2", 
    "entities", 
    "events", 
    "interfaces", 
    "migration", 
    "notations", 
    "proto_getter", 
    "search_processor", 
    "settings_getter", 
    "shared_errors", 
    "shared_find_criteria", 
    "shared_messages", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "with_metaclass", 
    "xmpp"
  ]
}

### messenger.proto.BWProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_BWProtoPlugin__defaultErrorHandler", 
    "_BWProtoPlugin__errorsHandlers", 
    "_BWProtoPlugin__getClanListener", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__onActionFailure", 
    "_BWProtoPlugin__onChatBanned", 
    "_BWProtoPlugin__onCommandInCooldown", 
    "_BWProtoPlugin__onMemberBanned", 
    "_BWProtoPlugin__passError", 
    "_addChatActionsListeners", 
    "_removeChatActionsListeners", 
    "channels", 
    "clanListener", 
    "clear", 
    "connect", 
    "disconnect", 
    "isConnected", 
    "onChatActionFailure", 
    "serviceChannel", 
    "setFilters", 
    "users", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__getClanListener

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onActionFailure

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onChatBanned

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__onMemberBanned

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._BWProtoPlugin__passError

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._addChatActionsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin._removeChatActionsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.onChatActionFailure

- Kind: method
- Signature: (self, chatAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin"
}

### messenger.proto.BWProtoPlugin_chat2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BWProtoPlugin__adminChat", 
    "_BWProtoPlugin__arenaChat", 
    "_BWProtoPlugin__battleCmd", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__provider", 
    "_BWProtoPlugin__unitChat", 
    "_BWProtoPlugin__users", 
    "_BWProtoPlugin__voipCtrl", 
    "_BWProtoPlugin__voipProvider", 
    "adminChat", 
    "arenaChat", 
    "battleCmd", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "onActionReceived", 
    "provider", 
    "setFilters", 
    "unitChat", 
    "users", 
    "view", 
    "voipController", 
    "voipProvider"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.BWProtoPlugin_chat2.adminChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.arenaChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.battleCmd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.onActionReceived

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.provider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.unitChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.users

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.voipController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWProtoPlugin_chat2.voipProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.BWProtoPlugin_chat2"
}

### messenger.proto.BWServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.BWServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWServerSettings"
}

### messenger.proto.BWServerSettings_chat2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.BWServerSettings_chat2.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.BWServerSettings_chat2"
}

### messenger.proto.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.IProtoPlugin"
}

### messenger.proto.MigrationPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_MigrationPlugin__bw2Proto", 
    "_MigrationPlugin__bwProto", 
    "_MigrationPlugin__contacts", 
    "_MigrationPlugin__messages", 
    "_MigrationPlugin__onPluginConnected", 
    "_MigrationPlugin__onPluginDisconnected", 
    "_MigrationPlugin__xmppProto", 
    "clear", 
    "connect", 
    "contacts", 
    "disconnect", 
    "isConnected", 
    "messages"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.MigrationPlugin._MigrationPlugin__onPluginConnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.MigrationPlugin"
}

### messenger.proto.MigrationServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.MigrationServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.MigrationServerSettings"
}

### messenger.proto.PROTO_TYPE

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

### messenger.proto.ProtoPluginsDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_invoke", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.ProtoPluginsDecorator.BW

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.BW_CHAT2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.MIGRATION

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.XMPP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ProtoPluginsDecorator.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ProtoPluginsDecorator"
}

### messenger.proto.ROPropertyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### messenger.proto.ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_getSystemChannels", 
    "_isXmppEnabled", 
    "_isXmppMucChannelEnabled", 
    "_isXmppUserRoomsEnabled", 
    "clear", 
    "getSystemChannels", 
    "isUserRoomsEnabled", 
    "isXmppClansEnabled", 
    "update", 
    "useToShowContacts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.ServerSettings.BW

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.BW_CHAT2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.MIGRATION

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.XMPP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings._getSystemChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings._isXmppEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings._isXmppMucChannelEnabled

- Kind: method
- Signature: (self, channelType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings._isXmppUserRoomsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.getSystemChannels

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.isUserRoomsEnabled

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.isXmppClansEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.ServerSettings.useToShowContacts

- Kind: method
- Signature: (self, protoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.ServerSettings"
}

### messenger.proto.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.XmppPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_XmppPlugin__clanListener", 
    "_XmppPlugin__clearClanListener", 
    "_XmppPlugin__client", 
    "_XmppPlugin__connection", 
    "_XmppPlugin__contacts", 
    "_XmppPlugin__finiClientEnv", 
    "_XmppPlugin__getClanListener", 
    "_XmppPlugin__initClientEnv", 
    "_XmppPlugin__isClientInited", 
    "_XmppPlugin__logger", 
    "_XmppPlugin__messages", 
    "_XmppPlugin__nicknameResolver", 
    "clanListener", 
    "clear", 
    "client", 
    "connect", 
    "contacts", 
    "disconnect", 
    "init", 
    "isConnected", 
    "logger", 
    "messages", 
    "nicknames", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.XmppPlugin._XmppPlugin__clearClanListener

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin._XmppPlugin__finiClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin._XmppPlugin__getClanListener

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin._XmppPlugin__initClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.clanListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.logger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.nicknames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppPlugin"
}

### messenger.proto.XmppServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "altConnections", 
    "boshConnections", 
    "clear", 
    "connections", 
    "domain", 
    "enabled", 
    "getChannelByType", 
    "getConnectionsIterator", 
    "getFullJID", 
    "isEnabled", 
    "isMucServiceAllowed", 
    "mucServices", 
    "port", 
    "resource", 
    "update", 
    "userRoomsService"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.XmppServerSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.getChannelByType

- Kind: method
- Signature: (self, channelType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.getConnectionsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.getFullJID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.isMucServiceAllowed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto.XmppServerSettings.userRoomsService

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.XmppServerSettings"
}

### messenger.proto._proto_type_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto._proto_type_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto._proto_type_getter"
}

### messenger.proto.proto_getter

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

### messenger.proto.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.proto_getter"
}

### messenger.proto.settings_getter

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

### messenger.proto.settings_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.settings_getter"
}

### messenger.proto.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.with_metaclass

- Kind: function
- Signature: (meta, *bases)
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

- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.clear (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.connect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.disconnect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.goToReplay (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.init (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.isConnected (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.onActionReceived (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.setFilters (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_METHOD → messenger.proto.BWProtoPlugin_chat2.view (Runtime class dictionary)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.adminChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.arenaChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.battleCmd (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.provider (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.unitChat (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.users (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.voipController (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — DECLARES_PROPERTY → messenger.proto.BWProtoPlugin_chat2.voipProvider (Runtime property descriptor)
- messenger.proto.BWProtoPlugin_chat2 — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__onActionFailure (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__onChatBanned (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__onMemberBanned (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._BWProtoPlugin__passError (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._addChatActionsListeners (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin._removeChatActionsListeners (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.onChatActionFailure (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — DECLARES_METHOD → messenger.proto.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.BWProtoPlugin — INHERITS → messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.BWProtoPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.BWServerSettings_chat2 — DECLARES_METHOD → messenger.proto.BWServerSettings_chat2.isEnabled (Runtime class dictionary)
- messenger.proto.BWServerSettings_chat2 — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.BWServerSettings — DECLARES_METHOD → messenger.proto.BWServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.BWServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.IProtoPlugin — DECLARES_METHOD → messenger.proto.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_METHOD → messenger.proto.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.MigrationPlugin — DECLARES_PROPERTY → messenger.proto.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.MigrationPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.MigrationServerSettings — DECLARES_METHOD → messenger.proto.MigrationServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.MigrationServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator._invoke (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.clear (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.connect (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.disconnect (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.goToReplay (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.init (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.setFilters (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_METHOD → messenger.proto.ProtoPluginsDecorator.view (Runtime class dictionary)
- messenger.proto.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.proto.ProtoPluginsDecorator.BW (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.proto.ProtoPluginsDecorator.BW_CHAT2 (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.proto.ProtoPluginsDecorator.MIGRATION (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator — DECLARES_PROPERTY → messenger.proto.ProtoPluginsDecorator.XMPP (Runtime property descriptor)
- messenger.proto.ProtoPluginsDecorator — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.ROPropertyMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings._getSystemChannels (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings._isXmppEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings._isXmppMucChannelEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings._isXmppUserRoomsEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.clear (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.getSystemChannels (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.isUserRoomsEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.isXmppClansEnabled (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.update (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_METHOD → messenger.proto.ServerSettings.useToShowContacts (Runtime class dictionary)
- messenger.proto.ServerSettings — DECLARES_PROPERTY → messenger.proto.ServerSettings.BW (Runtime property descriptor)
- messenger.proto.ServerSettings — DECLARES_PROPERTY → messenger.proto.ServerSettings.BW_CHAT2 (Runtime property descriptor)
- messenger.proto.ServerSettings — DECLARES_PROPERTY → messenger.proto.ServerSettings.MIGRATION (Runtime property descriptor)
- messenger.proto.ServerSettings — DECLARES_PROPERTY → messenger.proto.ServerSettings.XMPP (Runtime property descriptor)
- messenger.proto.ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_METHOD → messenger.proto.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.XmppPlugin — DECLARES_PROPERTY → messenger.proto.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.XmppPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_METHOD → messenger.proto.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.XmppServerSettings — DECLARES_PROPERTY → messenger.proto.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.XmppServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto._proto_type_getter — DECLARES_METHOD → messenger.proto._proto_type_getter.get (Runtime class dictionary)
- messenger.proto._proto_type_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.proto_getter — DECLARES_METHOD → messenger.proto.proto_getter.get (Runtime class dictionary)
- messenger.proto.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.settings_getter — DECLARES_METHOD → messenger.proto.settings_getter.get (Runtime class dictionary)
- messenger.proto.settings_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto — IMPORTS → messenger.proto.bw (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.bw_chat2 (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.entities (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.events (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.interfaces (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.migration (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.notations (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.search_processor (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.shared_errors (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.shared_find_criteria (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.shared_messages (Runtime module namespace reference)
- messenger.proto — IMPORTS → messenger.proto.xmpp (Runtime module namespace reference)
- messenger.proto — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:20Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 136 relationships.
