# messenger.gui.Scaleform.data.message_formatters runtime API

- Module: messenger.gui.Scaleform.data.message_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:42Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.message_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BaseMessageFormatter", 
    "CommendationsMessageFormatter", 
    "DYN_SQUAD_TYPE", 
    "DynamicSquadMessageFormatter", 
    "ErrorMessageFormatter", 
    "FILL_COLORS", 
    "FairplayWarningMessageFormatter", 
    "WarningMessageFormatter", 
    "_MESSAGE_FORMATTERS_MAP", 
    "absolute_import", 
    "g_settings", 
    "getMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFillColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFillColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.DYN_SQUAD_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "OWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FONT_COLOR_GENERAL", 
    "FONT_COLOR_TEAM_SIDE_BASED", 
    "_DYN_SQUAD_IMAGE", 
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFillColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.FILL_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FONT_COLOR_GENERAL", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

### messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.data.message_formatters.getMessageFormatter

- Kind: function
- Signature: (actionMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/message_formatters.py", 
    "first_line": 123, 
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

- messenger.gui.Scaleform.data.message_formatters.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter — INHERITS → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.DYN_SQUAD_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter — INHERITS → messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter — INHERITS → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.FILL_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter — INHERITS → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter — DECLARES_METHOD → messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter — INHERITS → messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:42Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
