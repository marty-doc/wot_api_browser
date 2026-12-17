# battle_royale.messenger.formatters runtime API

- Module: battle_royale.messenger.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:25Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### battle_royale.messenger.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BRProgressionSystemMessageFormatter", 
    "SYS_MESSAGE_TYPE", 
    "absolute_import", 
    "registerMessengerServerFormatter", 
    "registerMessengerServerFormatters", 
    "serverFormatters", 
    "service_channel"
  ]
}

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRProgressionSystemMessageFormatter__BATTLE_ROYALE_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__ST_PATRICK_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__battleRoyaleController", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._formatSingleStageCompletion

- Kind: method
- Signature: (self, message, stageInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "stageInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.registerMessengerServerFormatter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "msgType", 
      "formatter", 
      "replace"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.registerMessengerServerFormatters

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
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/__init__.py", 
    "first_line": 12, 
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

- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._format (Runtime class dictionary)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters — IMPORTS → battle_royale.messenger.formatters.service_channel (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:25Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
