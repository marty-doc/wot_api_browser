# gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:03Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ClanProfileBaseView", 
    "ClanProfileSummaryViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView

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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._getHeaderButtonStateVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._initHeaderBtnStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._onAppSuccessfullySent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._sendApplication

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateClanEmblem

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateDummy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onHeaderButtonClick

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.setClanDossier

- Kind: method
- Signature: (self, clanDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_updateFortBlockS", 
    "as_updateGeneralBlockS", 
    "as_updateGlobalMapBlockS", 
    "as_updateLeaguesBlockS", 
    "as_updateStatusS", 
    "hyperLinkGotoDetailsMap", 
    "hyperLinkGotoMap", 
    "sendRequestHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateFortBlockS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateGeneralBlockS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateGlobalMapBlockS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateLeaguesBlockS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateStatusS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.hyperLinkGotoDetailsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.hyperLinkGotoMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.sendRequestHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanProfileSummaryViewMeta.py", 
    "first_line": 19, 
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

- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._getHeaderButtonStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._onAppSuccessfullySent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._sendApplication (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileBaseView — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateFortBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateGeneralBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateGlobalMapBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateLeaguesBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.as_updateStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.hyperLinkGotoDetailsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.hyperLinkGotoMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta.sendRequestHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:03Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
