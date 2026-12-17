# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView runtime API

- Module: gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:21Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLANS_ALIASES", 
    "ClanProfileBaseView", 
    "ClanProfileGlobalMapView", 
    "absolute_import", 
    "adisp_process", 
    "isValueAvailable"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.CLANS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "CLAN_PERSONAL_INVITES_VIEW_ALIAS", 
    "CLAN_PERSONAL_INVITES_WINDOW_PY", 
    "CLAN_PERSONAL_INVITES_WINDOW_UI", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_VIEW_ALIAS", 
    "CLAN_PROFILE_INVITES_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_UI", 
    "CLAN_PROFILE_PERSONNEL_VIEW_ALIAS", 
    "CLAN_PROFILE_PERSONNEL_VIEW_LINKAGE", 
    "CLAN_PROFILE_PROVINCE_RENDERER", 
    "CLAN_PROFILE_REQUESTS_VIEW_ALIAS", 
    "CLAN_PROFILE_REQUESTS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SELF_PROVINCE_RENDERER", 
    "CLAN_PROFILE_SEND_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_ALIAS", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SUMMARY_VIEW_ALIAS", 
    "CLAN_PROFILE_SUMMARY_VIEW_LINKAGE", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_LINKAGE", 
    "CLAN_SEARCH_INFO_PY", 
    "CLAN_SEARCH_WINDOW_PY", 
    "INVITE_WINDOW_DUMMY_NO_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ALL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_PROCESSED", 
    "INVITE_WINDOW_DUMMY_NO_PERSONAL_INVITES", 
    "INVITE_WINDOW_DUMMY_NO_PROCESSED", 
    "INVITE_WINDOW_DUMMY_SERVER_ERROR", 
    "INVITE_WINDOW_FILTER_ACTUAL", 
    "INVITE_WINDOW_FILTER_ALL", 
    "INVITE_WINDOW_FILTER_EXPIRED", 
    "INVITE_WINDOW_FILTER_PROCESSED", 
    "INVITE_WINDOW_INVITES_FILTERS", 
    "INVITE_WINDOW_REQUESTS_FILTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._getHeaderButtonStateVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._initHeaderBtnStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._onAppSuccessfullySent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._sendApplication

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateClanEmblem

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateDummy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateHeaderState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onHeaderButtonClick

- Kind: method
- Signature: (self, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.setClanDossier

- Kind: method
- Signature: (self, clanDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "hideWaiting", 
    "setClanDossier", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileGlobalMapView.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileGlobalMapView.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.setClanDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView", 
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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileGlobalMapView.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.adisp_process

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.isValueAvailable

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "getter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/data_wrapper/utils.py", 
    "first_line": 23, 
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

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.CLANS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._getHeaderButtonStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._onAppSuccessfullySent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._sendApplication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — INHERITS → gui.Scaleform.daapi.view.meta.ClanProfileBaseViewMeta.ClanProfileBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — INHERITS → gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileBaseView — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileGlobalMapView.ClanProfileGlobalMapView — INHERITS → gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:21Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
