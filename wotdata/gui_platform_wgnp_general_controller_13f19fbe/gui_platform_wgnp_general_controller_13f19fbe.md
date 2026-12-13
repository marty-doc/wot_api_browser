# gui.platform.wgnp.general.controller runtime API

- Module: gui.platform.wgnp.general.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:40Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.general.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_COUNTRY_CONTEXT", 
    "AccountCountryParams", 
    "AsyncReturn", 
    "GeneralAccountCountryStatus", 
    "IWGNPGeneralRequestController", 
    "StatusesMixin", 
    "WGNPGeneralRequestController", 
    "WGNPRequestController", 
    "createAccountCountryStatusFromResponse", 
    "typing", 
    "wg_async"
  ]
}

### gui.platform.wgnp.general.controller.ACCOUNT_COUNTRY_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.wgnp.general.controller.AccountCountryParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

### gui.platform.wgnp.general.controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "country"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.GeneralAccountCountryStatus"
}

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.IWGNPGeneralRequestController"
}

### gui.platform.wgnp.general.controller.StatusesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin._updateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.StatusesMixin.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController"
  ]
}

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPGeneralRequestController"
}

### gui.platform.wgnp.general.controller.WGNPRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "lobbyContext", 
    "settings"
  ], 
  "bases": [
    "gui.platform.base.controller.PlatformRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.wgnp.general.controller.WGNPRequestController._request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController"
}

### gui.platform.wgnp.general.controller.WGNPRequestController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController"
}

### gui.platform.wgnp.general.controller.createAccountCountryStatusFromResponse

- Kind: function
- Signature: (response)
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

- gui.platform.wgnp.general.controller.AccountCountryParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.general.controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country (Runtime property descriptor)
- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_METHOD → gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController — DECLARES_METHOD → gui.platform.wgnp.general.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.general.controller.WGNPRequestController — DECLARES_PROPERTY → gui.platform.wgnp.general.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.general.controller.WGNPRequestController — INHERITS → gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller — IMPORTS → typing (Runtime module namespace reference)
- gui.platform.wgnp.general.controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:40Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 31 relationships.
