# web.web_client_api.referral_program runtime API

- Module: web.web_client_api.referral_program
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:15Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### web.web_client_api.referral_program

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Field", 
    "IReferralProgramController", 
    "ReferralProgramWebApi", 
    "W2CSchema", 
    "_CloseReferralProgramViewSchema", 
    "_OpenContentPage", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.referral_program.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.referral_program.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.Field"
}

### web.web_client_api.referral_program.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.Field"
}

### web.web_client_api.referral_program.IReferralProgramController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### web.web_client_api.referral_program.IReferralProgramController.getBubbleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.IReferralProgramController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.IReferralProgramController.isFirstIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.IReferralProgramController.isNewReferralSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.IReferralProgramController.setReferralHardDisabled

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.IReferralProgramController.updateBubble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.IReferralProgramController"
}

### web.web_client_api.referral_program.ReferralProgramWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ReferralProgramWebApi__referralCtrl", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "closeReferralProgramView", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.referral_program.ReferralProgramWebApi.closeReferralProgramView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.ReferralProgramWebApi"
}

### web.web_client_api.referral_program.ReferralProgramWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.referral_program.ReferralProgramWebApi"
}

### web.web_client_api.referral_program.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.referral_program._CloseReferralProgramViewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.referral_program._OpenContentPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "url"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.referral_program.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.referral_program.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.referral_program.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.referral_program.Field — DECLARES_METHOD → web.web_client_api.referral_program.Field.hasType (Runtime class dictionary)
- web.web_client_api.referral_program.Field — DECLARES_METHOD → web.web_client_api.referral_program.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.referral_program.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_METHOD → web.web_client_api.referral_program.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_METHOD → web.web_client_api.referral_program.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_METHOD → web.web_client_api.referral_program.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_METHOD → web.web_client_api.referral_program.IReferralProgramController.updateBubble (Runtime class dictionary)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_PROPERTY → web.web_client_api.referral_program.IReferralProgramController.isEnabled (Runtime property descriptor)
- web.web_client_api.referral_program.IReferralProgramController — DECLARES_PROPERTY → web.web_client_api.referral_program.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- web.web_client_api.referral_program.IReferralProgramController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.referral_program.ReferralProgramWebApi — DECLARES_METHOD → web.web_client_api.referral_program.ReferralProgramWebApi.closeReferralProgramView (Runtime class dictionary)
- web.web_client_api.referral_program.ReferralProgramWebApi — DECLARES_METHOD → web.web_client_api.referral_program.ReferralProgramWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.referral_program.ReferralProgramWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.referral_program.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.referral_program._CloseReferralProgramViewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.referral_program._OpenContentPage — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.referral_program.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.referral_program — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:15Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
