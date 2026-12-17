# gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:02Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ClanProfileBaseView", 
    "ClanProfilePersonnelViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_dispose", 
    "_getHeaderButtonStateVO", 
    "_hideWaiting", 
    "_initHeaderBtnStates", 
    "_onAppSuccessfullySent", 
    "_populate", 
    "_sendApplication", 
    "_showWaiting", 
    "_updateClanEmblem", 
    "_updateClanInfo", 
    "_updateDummy", 
    "_updateHeaderState", 
    "onAccountWebVitalInfoChanged", 
    "onClanEmblem128x128Received", 
    "onClanEnableChanged", 
    "onClanWebVitalInfoChanged", 
    "onHeaderButtonClick", 
    "setClanDossier"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._getHeaderButtonStateVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "actionBtnVisible", 
      "actionBtnLabel", 
      "iconBtnVisible", 
      "topTFVisible", 
      "middleTFVisible", 
      "actionId", 
      "actionBtnTooltip", 
      "middleTF", 
      "topTF"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "False", 
      "False", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._initHeaderBtnStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._onAppSuccessfullySent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._sendApplication

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateClanEmblem

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateDummy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onHeaderButtonClick

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.setClanDossier

- Kind: method
- Signature: (self, clanDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileBaseView.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_getMembersDPS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta.as_getMembersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfilePersonnelViewMeta.py", 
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

- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._getHeaderButtonStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._onAppSuccessfullySent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._sendApplication (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfileBaseView — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta.as_getMembersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:02Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
