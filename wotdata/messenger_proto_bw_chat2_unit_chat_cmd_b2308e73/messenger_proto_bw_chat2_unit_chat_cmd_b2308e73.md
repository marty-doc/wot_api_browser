# messenger.proto.bw_chat2.unit_chat_cmd runtime API

- Module: messenger.proto.bw_chat2.unit_chat_cmd
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:43Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.unit_chat_cmd

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IUnitCommandFactory", 
    "OutChatCommand", 
    "PROTO_TYPE", 
    "ReceivedUnitChatCommand", 
    "UNIT_CHAT_COMMANDS", 
    "UNIT_CHAT_COMMANDS_BY_NAMES", 
    "UnitCommandFactory", 
    "_MINIMAP_CMD_ID", 
    "_OutCmdDecorator", 
    "_ReceivedCmdDecorator", 
    "absolute_import", 
    "cmd", 
    "cmdID", 
    "cmdName", 
    "messageArgs"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd.IUnitCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd.OutChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### messenger.proto.bw_chat2.unit_chat_cmd.ReceivedUnitChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createByAction", 
    "createByMapPos"
  ], 
  "bases": [
    "messenger.proto.interfaces.IUnitCommandFactory"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByAction

- Kind: method
- Signature: (actionID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByMapPos

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._MINIMAP_CMD_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_name", 
    "getCommand", 
    "getID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities.OutChatCommand"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_commandID", 
    "getCommandText", 
    "getID", 
    "getMapPosX", 
    "getMapPosY", 
    "getProtoType", 
    "isOnMinimap"
  ], 
  "bases": [
    "messenger.proto.entities.ReceivedUnitChatCommand"
  ]
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosX

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosY

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.isOnMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.unit_chat_cmd.cmd

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "cooldownPeriod", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "msgText", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "messenger_common_chat2.UnitChatCommand"
}

### messenger.proto.bw_chat2.unit_chat_cmd.cmdID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.unit_chat_cmd.cmdName

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.bw_chat2.unit_chat_cmd.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "int32Arg1", 
      "int64Arg1", 
      "floatArg1", 
      "strArg1", 
      "strArg2", 
      "int8Arg1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 60, 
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

- messenger.proto.bw_chat2.unit_chat_cmd.IUnitCommandFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.OutChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.ReceivedUnitChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByMapPos (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory — INHERITS → messenger.proto.interfaces.IUnitCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator — INHERITS → messenger.proto.entities.OutChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosX (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosY (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — DECLARES_METHOD → messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator — INHERITS → messenger.proto.entities.ReceivedUnitChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd — EXPOSES_RUNTIME_INSTANCE → messenger_common_chat2.UnitChatCommand (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:43Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 19 relationships.
