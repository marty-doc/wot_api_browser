# gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:51Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "SendInvitesWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_enableDescriptionS", 
    "as_enableMassSendS", 
    "as_onContactUpdatedS", 
    "as_onListStateChangedS", 
    "as_onReceiveSendInvitesCooldownS", 
    "as_setDefaultOnlineFlagS", 
    "as_setInvalidUserTagsS", 
    "as_setWindowTitleS", 
    "getAllAvailableContacts", 
    "sendInvites", 
    "setOnlineFlag", 
    "showError"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_enableDescriptionS

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_enableMassSendS

- Kind: method
- Signature: (self, isEnabled, addAllTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "addAllTooltip"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onContactUpdatedS

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onListStateChangedS

- Kind: method
- Signature: (self, isEmpty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onReceiveSendInvitesCooldownS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setDefaultOnlineFlagS

- Kind: method
- Signature: (self, onlineFlag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlineFlag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setInvalidUserTagsS

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.getAllAvailableContacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.setOnlineFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.showError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SendInvitesWindowMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_enableDescriptionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_enableMassSendS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onContactUpdatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onListStateChangedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_onReceiveSendInvitesCooldownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setDefaultOnlineFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setInvalidUserTagsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.getAllAvailableContacts (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.sendInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.setOnlineFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta.showError (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SendInvitesWindowMeta.SendInvitesWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:51Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
