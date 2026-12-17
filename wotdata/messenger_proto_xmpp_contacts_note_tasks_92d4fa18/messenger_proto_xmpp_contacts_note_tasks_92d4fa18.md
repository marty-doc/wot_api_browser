# messenger.proto.xmpp.contacts.note_tasks runtime API

- Module: messenger.proto.xmpp.contacts.note_tasks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:07Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts.note_tasks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CLIENT_ACTION_ID", 
    "CONTACT_LIMIT", 
    "ContactTask", 
    "NotesListTask", 
    "RemoveNoteTask", 
    "RemoveNotesTask", 
    "SeqTask", 
    "SetNoteTask", 
    "SharedUserEntity", 
    "SoftException", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "_NoteTask", 
    "absolute_import", 
    "canNoteAutoDelete", 
    "contact_note", 
    "errors", 
    "g_messengerEvents"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.CONTACT_LIMIT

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

### messenger.proto.xmpp.contacts.note_tasks.ContactTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_doNotify", 
    "_doSync", 
    "_getUser", 
    "_jid", 
    "_name", 
    "canShadowMode", 
    "clear", 
    "clone", 
    "createSeqTask", 
    "getContext", 
    "getJID", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._doNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "user", 
      "nextRev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protoType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.createSeqTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "_offset", 
    "isRequired", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doRun", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SeqTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isRequired", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.SeqTask.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SeqTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SeqTask.sync

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SeqTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/tasks.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "_text", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.contacts.note_tasks.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.TaskResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLEAR", 
    "CLONE", 
    "CREATE_SEQ", 
    "REMOVE", 
    "RUNNING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks.USER_ACTION_ID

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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG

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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.note_tasks._NoteTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doSync", 
    "_update", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.ContactTask"
  ]
}

### messenger.proto.xmpp.contacts.note_tasks._NoteTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks._NoteTask._update

- Kind: method
- Signature: (self, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "note"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks._NoteTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.note_tasks.canNoteAutoDelete

- Kind: function
- Signature: (contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/note_tasks.py", 
    "first_line": 13, 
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

- messenger.proto.xmpp.contacts.note_tasks.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask._doNotify (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask._getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.ContactTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.NotesListTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.NotesListTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.NotesListTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask — INHERITS → messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask — INHERITS → messenger.proto.xmpp.contacts.note_tasks._NoteTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask — INHERITS → messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SeqTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SeqTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SetNoteTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask — INHERITS → messenger.proto.xmpp.contacts.note_tasks._NoteTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.TaskResult — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks._NoteTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks._NoteTask._update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.note_tasks._NoteTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask — INHERITS → messenger.proto.xmpp.contacts.tasks.ContactTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.note_tasks — IMPORTS → messenger.proto.xmpp.extensions.contact_note (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:07Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 50 relationships.
