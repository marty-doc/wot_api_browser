# shared_utils.account_helpers.ClientInvitations runtime API

- Module: shared_utils.account_helpers.ClientInvitations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:16Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### shared_utils.account_helpers.ClientInvitations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "ClientInvitations", 
    "INVITATION_STATUS", 
    "InvitationScope", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ReplayClientInvitations", 
    "UniqueId", 
    "absolute_import", 
    "getCurrentTimestamp", 
    "getServerUTCTime", 
    "namedtuple", 
    "partial", 
    "safeCancelCallback", 
    "viewvalues"
  ]
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientInvitations__onInviteExpired", 
    "_cancelInvitations", 
    "_clearExpiryCallback", 
    "_loadExpiryCallback", 
    "_onInvitationResponseReceived", 
    "acceptInvitation", 
    "clear", 
    "declineInvitation", 
    "getInvites", 
    "onProxyBecomeNonPlayer", 
    "onProxyBecomePlayer", 
    "processInvitations", 
    "sendInvitation", 
    "setProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._ClientInvitations__onInviteExpired

- Kind: method
- Signature: (self, inviteId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inviteId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._cancelInvitations

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._clearExpiryCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._loadExpiryCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._onInvitationResponseReceived

- Kind: method
- Signature: (self, newStatus, invitationId, senderID, callback, _, code, errStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "newStatus", 
      "invitationId", 
      "senderID", 
      "callback", 
      "_", 
      "code", 
      "errStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.acceptInvitation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invitationID", 
      "senderID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.declineInvitation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invitationID", 
      "senderID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.getInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.processInvitations

- Kind: method
- Signature: (self, invitations, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invitations", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.sendInvitation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.setProxy

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.INVITATION_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCEPTED", 
    "CANCELED", 
    "DECLINED", 
    "ERROR", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED"
  ], 
  "bases": []
}

### shared_utils.account_helpers.ClientInvitations.InvitationScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACCOUNT", 
    "AVATAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.ClientInvitations.LOG_CURRENT_EXCEPTION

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

### shared_utils.account_helpers.ClientInvitations.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### shared_utils.account_helpers.ClientInvitations.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "processInvitations"
  ], 
  "bases": [
    "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
  ]
}

### shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations.processInvitations

- Kind: method
- Signature: (self, invitations, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invitations", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/account_helpers/ClientInvitations.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.UniqueId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UniqueId(id, senderID)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### shared_utils.account_helpers.ClientInvitations.UniqueId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.UniqueId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UniqueId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.UniqueId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UniqueId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### shared_utils.account_helpers.ClientInvitations.UniqueId.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

### shared_utils.account_helpers.ClientInvitations.UniqueId.senderID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

### shared_utils.account_helpers.ClientInvitations.getCurrentTimestamp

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### shared_utils.account_helpers.ClientInvitations.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.account_helpers.ClientInvitations.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.account_helpers.ClientInvitations.viewvalues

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

- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations._ClientInvitations__onInviteExpired (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations._cancelInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations._clearExpiryCallback (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations._loadExpiryCallback (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations._onInvitationResponseReceived (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.acceptInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.clear (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.declineInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.getInvites (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomeNonPlayer (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomePlayer (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.processInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.sendInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ClientInvitations.setProxy (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.InvitationScope — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations.processInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations — INHERITS → shared_utils.account_helpers.ClientInvitations.ClientInvitations (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.UniqueId — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.UniqueId._asdict (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.UniqueId — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.UniqueId._make (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.UniqueId — DECLARES_METHOD → shared_utils.account_helpers.ClientInvitations.UniqueId._replace (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.UniqueId — DECLARES_PROPERTY → shared_utils.account_helpers.ClientInvitations.UniqueId.id (Runtime property descriptor)
- shared_utils.account_helpers.ClientInvitations.UniqueId — DECLARES_PROPERTY → shared_utils.account_helpers.ClientInvitations.UniqueId.senderID (Runtime property descriptor)
- shared_utils.account_helpers.ClientInvitations.UniqueId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations — IMPORTS → AccountCommands (Runtime module namespace reference)
- shared_utils.account_helpers.ClientInvitations — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:16Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 27 relationships.
