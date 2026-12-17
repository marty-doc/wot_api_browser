# gui.wgcg.elen.contexts runtime API

- Module: gui.wgcg.elen.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:58Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.wgcg.elen.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EventBoardsGetEventDataCtx", 
    "EventBoardsGetHangarFlagCtx", 
    "EventBoardsGetLeaderboardCtx", 
    "EventBoardsGetMyEventTopCtx", 
    "EventBoardsGetMyLeaderboardPositionCtx", 
    "EventBoardsGetPlayerDataCtx", 
    "EventBoardsGetPlayerProgressionCtx", 
    "EventBoardsJoinEventCtx", 
    "EventBoardsLeaveEventCtx", 
    "EventBoardsRequestCtx", 
    "RequestCtx", 
    "WebRequestDataType"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBoardsGetLeaderboardCtx__eventID", 
    "_EventBoardsGetLeaderboardCtx__leaderboardID", 
    "_EventBoardsGetLeaderboardCtx__pageNumber", 
    "getEventID", 
    "getLeaderboardID", 
    "getPageNumber", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsGetMyEventTopCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventBoardsGetMyLeaderboardPositionCtx__eventID", 
    "_EventBoardsGetMyLeaderboardPositionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventBoardsGetPlayerProgressionCtx__eventID", 
    "_EventBoardsGetPlayerProgressionCtx__leaderboardID", 
    "getEventID", 
    "getLeaderboardID", 
    "getRequestType", 
    "getSingulizerKey"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsJoinEventCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsJoinEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsJoinEventCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsJoinEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsJoinEventCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsJoinEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EventBoardsLeaveEventCtx__eventID", 
    "getEventID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.elen.contexts.EventBoardsRequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_needShowErrorNotification", 
    "isAuthorizationRequired", 
    "isClanSyncRequired", 
    "needShowErrorNotification"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.elen.contexts.EventBoardsRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.EventBoardsRequestCtx.needShowErrorNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.EventBoardsRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.elen.contexts.RequestCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.getWaitingID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.onResponseReceived

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.setWaitingID

- Kind: method
- Signature: (self, waitingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.RequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.elen.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.elen.contexts.WebRequestDataType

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetEventDataCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetHangarFlagCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getLeaderboardID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getPageNumber (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetLeaderboardCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyEventTopCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getLeaderboardID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetMyLeaderboardPositionCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerDataCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getLeaderboardID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsGetPlayerProgressionCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsJoinEventCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsJoinEventCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsJoinEventCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsJoinEventCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsJoinEventCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx.getEventID (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsLeaveEventCtx — INHERITS → gui.wgcg.elen.contexts.EventBoardsRequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.EventBoardsRequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsRequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsRequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.EventBoardsRequestCtx.needShowErrorNotification (Runtime class dictionary)
- gui.wgcg.elen.contexts.EventBoardsRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.clear (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.isProcessing (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.startProcessing (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.elen.contexts.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.wgcg.elen.contexts.RequestCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.elen.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:58Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 48 relationships.
