# messenger.formatters.users_messages runtime API

- Module: messenger.formatters.users_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:13Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### messenger.formatters.users_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONTACT_LIMIT", 
    "GUI_SETTINGS", 
    "MESSENGER_I18N_FILE", 
    "USER_ACTION_ID", 
    "_userTransferUserMsgKeys", 
    "absolute_import", 
    "getBroadcastIsInCoolDownMessage", 
    "getUserActionReceivedMessage", 
    "i18n", 
    "makeFriendshipRequestText", 
    "makeHtmlString"
  ]
}

### messenger.formatters.users_messages.CONTACT_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.users_messages.GUI_SETTINGS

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

### messenger.formatters.users_messages.MESSENGER_I18N_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.formatters.users_messages.USER_ACTION_ID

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

### messenger.formatters.users_messages.getBroadcastIsInCoolDownMessage

- Kind: function
- Signature: (coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.users_messages.getUserActionReceivedMessage

- Kind: function
- Signature: (actionIndex, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionIndex", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.users_messages.makeFriendshipRequestText

- Kind: function
- Signature: (user, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "user", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.users_messages.makeHtmlString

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.formatters.users_messages.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.users_messages.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.users_messages — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.formatters.users_messages — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:13Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 4 relationships.
