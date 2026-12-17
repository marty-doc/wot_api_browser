# web.web_client_api.ui.referral runtime API

- Module: web.web_client_api.ui.referral
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:48Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.referral

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IReferralProgramController", 
    "ReferralProgramPagesMixin", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "w2c"
  ]
}

### web.web_client_api.ui.referral.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.ui.referral.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.referral.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController"
}

### web.web_client_api.ui.referral.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.referral.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController"
}

### web.web_client_api.ui.referral.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.referral.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.referral.IReferralProgramController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.referral.ReferralProgramPagesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ReferralProgramPagesMixin__referralCtrl", 
    "openReferralProgramView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.referral.ReferralProgramPagesMixin.openReferralProgramView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ui.referral.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.referral.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_METHOD → web.web_client_api.ui.referral.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_METHOD → web.web_client_api.ui.referral.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_METHOD → web.web_client_api.ui.referral.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_METHOD → web.web_client_api.ui.referral.IReferralProgramController.updateBubble (Runtime class dictionary)
- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_PROPERTY → web.web_client_api.ui.referral.IReferralProgramController.isEnabled (Runtime property descriptor)
- web.web_client_api.ui.referral.IReferralProgramController — DECLARES_PROPERTY → web.web_client_api.ui.referral.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- web.web_client_api.ui.referral.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.referral.ReferralProgramPagesMixin — DECLARES_METHOD → web.web_client_api.ui.referral.ReferralProgramPagesMixin.openReferralProgramView (Runtime class dictionary)
- web.web_client_api.ui.referral.ReferralProgramPagesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.referral.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.referral — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:48Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
