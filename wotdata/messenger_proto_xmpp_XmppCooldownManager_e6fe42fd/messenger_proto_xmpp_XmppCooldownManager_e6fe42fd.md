# messenger.proto.xmpp.XmppCooldownManager runtime API

- Module: messenger.proto.xmpp.XmppCooldownManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:53Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.XmppCooldownManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "I18nActionID", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "XmppCooldownManager", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.XmppCooldownManager.I18nActionID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "actionID", 
    "getI18nName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppCooldownManager.I18nActionID.getI18nName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.I18nActionID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.I18nActionID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.I18nActionID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppCooldownManager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/XmppCooldownManager.py", 
    "first_line": 14, 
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

- messenger.proto.xmpp.XmppCooldownManager.I18nActionID — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.I18nActionID.getI18nName (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.I18nActionID — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.I18nActionID.getName (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.I18nActionID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppCooldownManager.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.adjust (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.fireEvent (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.getTime (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.isInProcess (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.process (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.reset (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager.validate (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.XmppCooldownManager.XmppCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:53Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
