# gui.wgcg.states runtime API

- Module: gui.wgcg.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:22Z
- Symbols: 179
- Resources: 0

## Runtime symbols

### gui.wgcg.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "AccessTokenData", 
    "AccountClanLimits", 
    "AvailableState", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "DefaultAccountClanLimits", 
    "DisabledState", 
    "IConnectionManager", 
    "ILobbyContext", 
    "LOGIN_STATE", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "LogInCtx", 
    "LogOutCtx", 
    "PingCtx", 
    "ReprInjector", 
    "ResponseCodes", 
    "RoamingState", 
    "UnavailableState", 
    "UndefinedState", 
    "WebControllerStates", 
    "WebRequestDataType", 
    "WgcgRequestResponse", 
    "_PING_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_PING_BACK_OFF_MAX_DELAY", 
    "_PING_BACK_OFF_MIN_DELAY", 
    "_PING_BACK_OFF_MODIFIER", 
    "_RELOGIN_CODES", 
    "_State", 
    "_WebState", 
    "adisp_async", 
    "adisp_process", 
    "backoff", 
    "dependency", 
    "g_webFactory", 
    "getClientLanguage", 
    "getPlayerDatabaseID", 
    "namedtuple", 
    "partial", 
    "time_utils"
  ]
}

### gui.wgcg.states.AUTH_TOKEN_REQUEST_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### gui.wgcg.states.AccessTokenData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AccessTokenData(accessToken, expiresAt)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accessToken", 
    "expiresAt"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.wgcg.states.AccessTokenData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccessTokenData", 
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

### gui.wgcg.states.AccessTokenData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AccessTokenData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccessTokenData", 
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

### gui.wgcg.states.AccessTokenData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AccessTokenData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccessTokenData", 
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

### gui.wgcg.states.AccessTokenData.accessToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

### gui.wgcg.states.AccessTokenData.expiresAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

### gui.wgcg.states.AccountClanLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountClanLimits__checkPermissions", 
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

### gui.wgcg.states.AccountClanLimits._AccountClanLimits__checkPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "permName", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canAcceptApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canAcceptInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canDeclineApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canDeclineInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canHandleClanInvites

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canRevokeApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canRevokeInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canSearchClans

- Kind: method
- Signature: (self, pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canSeeTreasury

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canSendApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AccountClanLimits.canSendInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AvailableState__doLogOut", 
    "_AvailableState__doLogin", 
    "_AvailableState__processWaitingRequests", 
    "_getNextState", 
    "_sendRequest", 
    "clanSync", 
    "getAccessTokenData", 
    "getLimits", 
    "init", 
    "isAvailable", 
    "isLoggedOn", 
    "login", 
    "loginAsync", 
    "logout"
  ], 
  "bases": [
    "gui.wgcg.states._WebState"
  ]
}

### gui.wgcg.states.AvailableState._AvailableState__doLogOut

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState._AvailableState__doLogin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState._AvailableState__processWaitingRequests

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState._sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState.clanSync

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState.getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState.getLimits

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.AvailableState.login

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState.loginAsync

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.AvailableState.logout

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.AvailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.DefaultAccountClanLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

### gui.wgcg.states.DisabledState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

### gui.wgcg.states.DisabledState._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.DisabledState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

### gui.wgcg.states.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

### gui.wgcg.states.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

### gui.wgcg.states.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LOGIN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LOGGED_OFF", 
    "LOGGED_ON", 
    "LOGGING_IN", 
    "canDoLogin"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.states.LOGIN_STATE.canDoLogin

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LOGIN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LOG_DEBUG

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

### gui.wgcg.states.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.LogInCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "getTokenID", 
    "getUserDatabaseID", 
    "isJwt"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.states.LogInCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LogInCtx.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LogInCtx.getUserDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LogInCtx.isJwt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.LogOutCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.states.LogOutCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.LogOutCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.PingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.states.PingCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.PingCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.PingCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.PingCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.states.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.states.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states.RoamingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

### gui.wgcg.states.RoamingState._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.RoamingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.UnavailableState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancelPingCB", 
    "_ping", 
    "_schedulePingCB", 
    "_sendRequest", 
    "fini", 
    "invalidate"
  ], 
  "bases": [
    "gui.wgcg.states._WebState"
  ]
}

### gui.wgcg.states.UnavailableState._cancelPingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.UnavailableState._ping

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.UnavailableState._schedulePingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.UnavailableState._sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.UnavailableState.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.UnavailableState.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UnavailableState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.UndefinedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

### gui.wgcg.states.UndefinedState._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.UndefinedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WebControllerStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.states.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.states.WgcgRequestResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

### gui.wgcg.states.WgcgRequestResponse.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WgcgRequestResponse.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WgcgRequestResponse.getDataByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WgcgRequestResponse.getHeaderByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WgcgRequestResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.WgcgRequestResponse.mergeData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._PING_BACK_OFF_EXP_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgcg.states._PING_BACK_OFF_MAX_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgcg.states._PING_BACK_OFF_MIN_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgcg.states._PING_BACK_OFF_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.wgcg.states._State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_changeState", 
    "_getNextState", 
    "_makeErrorResponse", 
    "compare", 
    "connectionMgr", 
    "fini", 
    "getAccessTokenData", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isLoggedOn", 
    "lobbyContext", 
    "login", 
    "loginAsync", 
    "logout", 
    "sendRequest", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.states._State._changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State._getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State._makeErrorResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.compare

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.getAccessTokenData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states._State.getLimits

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.login

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.loginAsync

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states._State.logout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._State.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states._State.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sendRequest", 
    "compare", 
    "fini", 
    "getGateUrl", 
    "getWebRequester", 
    "init", 
    "sendRequest"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

### gui.wgcg.states._WebState._sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states._WebState.compare

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState.getGateUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/states.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states._WebState.sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.states._WebState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.states.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.g_webFactory

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.wgcg.factory.WebFactory"
}

### gui.wgcg.states.getClientLanguage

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.states.namedtuple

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

### gui.wgcg.states.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.states.AccessTokenData — DECLARES_METHOD → gui.wgcg.states.AccessTokenData._asdict (Runtime class dictionary)
- gui.wgcg.states.AccessTokenData — DECLARES_METHOD → gui.wgcg.states.AccessTokenData._make (Runtime class dictionary)
- gui.wgcg.states.AccessTokenData — DECLARES_METHOD → gui.wgcg.states.AccessTokenData._replace (Runtime class dictionary)
- gui.wgcg.states.AccessTokenData — DECLARES_PROPERTY → gui.wgcg.states.AccessTokenData.accessToken (Runtime property descriptor)
- gui.wgcg.states.AccessTokenData — DECLARES_PROPERTY → gui.wgcg.states.AccessTokenData.expiresAt (Runtime property descriptor)
- gui.wgcg.states.AccessTokenData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits._AccountClanLimits__checkPermissions (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — DECLARES_METHOD → gui.wgcg.states.AccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits — INHERITS → gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState._AvailableState__doLogOut (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState._AvailableState__doLogin (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState._AvailableState__processWaitingRequests (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState._getNextState (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState._sendRequest (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.clanSync (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.getLimits (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.init (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.isAvailable (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.isLoggedOn (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.login (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.loginAsync (Runtime class dictionary)
- gui.wgcg.states.AvailableState — DECLARES_METHOD → gui.wgcg.states.AvailableState.logout (Runtime class dictionary)
- gui.wgcg.states.AvailableState — INHERITS → gui.wgcg.states._WebState (Runtime class __bases__)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — DECLARES_METHOD → gui.wgcg.states.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.DefaultAccountClanLimits — INHERITS → gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.wgcg.states.DisabledState — DECLARES_METHOD → gui.wgcg.states.DisabledState._getNextState (Runtime class dictionary)
- gui.wgcg.states.DisabledState — INHERITS → gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.disconnect (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.isConnected (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_METHOD → gui.wgcg.states.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.areaID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.databaseID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.loginName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.states.IConnectionManager.url (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.clear (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.update (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_METHOD → gui.wgcg.states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext — DECLARES_PROPERTY → gui.wgcg.states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.wgcg.states.ILobbyContext — DECLARES_PROPERTY → gui.wgcg.states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.wgcg.states.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.LOGIN_STATE — DECLARES_METHOD → gui.wgcg.states.LOGIN_STATE.canDoLogin (Runtime class dictionary)
- gui.wgcg.states.LOGIN_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states.LogInCtx — DECLARES_METHOD → gui.wgcg.states.LogInCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states.LogInCtx — DECLARES_METHOD → gui.wgcg.states.LogInCtx.getTokenID (Runtime class dictionary)
- gui.wgcg.states.LogInCtx — DECLARES_METHOD → gui.wgcg.states.LogInCtx.getUserDatabaseID (Runtime class dictionary)
- gui.wgcg.states.LogInCtx — DECLARES_METHOD → gui.wgcg.states.LogInCtx.isJwt (Runtime class dictionary)
- gui.wgcg.states.LogInCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.LogOutCtx — DECLARES_METHOD → gui.wgcg.states.LogOutCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states.LogOutCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.PingCtx — DECLARES_METHOD → gui.wgcg.states.PingCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states.PingCtx — DECLARES_METHOD → gui.wgcg.states.PingCtx.isCaching (Runtime class dictionary)
- gui.wgcg.states.PingCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.ReprInjector — DECLARES_METHOD → gui.wgcg.states.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.states.ReprInjector — DECLARES_METHOD → gui.wgcg.states.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.states.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.RoamingState — DECLARES_METHOD → gui.wgcg.states.RoamingState._getNextState (Runtime class dictionary)
- gui.wgcg.states.RoamingState — INHERITS → gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState._cancelPingCB (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState._ping (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState._schedulePingCB (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState._sendRequest (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState.fini (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — DECLARES_METHOD → gui.wgcg.states.UnavailableState.invalidate (Runtime class dictionary)
- gui.wgcg.states.UnavailableState — INHERITS → gui.wgcg.states._WebState (Runtime class __bases__)
- gui.wgcg.states.UndefinedState — DECLARES_METHOD → gui.wgcg.states.UndefinedState._getNextState (Runtime class dictionary)
- gui.wgcg.states.UndefinedState — INHERITS → gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.WebControllerStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.states.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State._changeState (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State._getNextState (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State._makeErrorResponse (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.compare (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.fini (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.getLimits (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.getStateID (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.getWebRequester (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.init (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.invalidate (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.isAvailable (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.isLoggedOn (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.login (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.loginAsync (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.logout (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.sendRequest (Runtime class dictionary)
- gui.wgcg.states._State — DECLARES_METHOD → gui.wgcg.states._State.update (Runtime class dictionary)
- gui.wgcg.states._State — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState._sendRequest (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.compare (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.fini (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.getGateUrl (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.getWebRequester (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.init (Runtime class dictionary)
- gui.wgcg.states._WebState — DECLARES_METHOD → gui.wgcg.states._WebState.sendRequest (Runtime class dictionary)
- gui.wgcg.states._WebState — INHERITS → gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.states — EXPOSES_RUNTIME_INSTANCE → gui.wgcg.factory.WebFactory (Instance found in module global namespace)
- gui.wgcg.states — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.wgcg.states — IMPORTS → gui.shared.utils.backoff (Runtime module namespace reference)
- gui.wgcg.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.wgcg.states — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:22Z | runtime_introspection | Read-only REPL inventory: 179 symbols and 170 relationships.
