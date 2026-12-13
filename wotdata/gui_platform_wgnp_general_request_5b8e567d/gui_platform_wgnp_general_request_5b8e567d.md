# gui.platform.wgnp.general.request runtime API

- Module: gui.platform.wgnp.general.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:41Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.general.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountCountryParams", 
    "Params"
  ]
}

### gui.platform.wgnp.general.request.AccountCountryParams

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

### gui.platform.wgnp.general.request.Params

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_addHost", 
    "_prepareHeaders", 
    "_prepareUrl", 
    "addUserAgentHeader", 
    "auth", 
    "encodePostData", 
    "getHash", 
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.wgnp.general.request.Params._addHost

- Kind: method
- Signature: (self, host, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

### gui.platform.wgnp.general.request.Params._prepareHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

### gui.platform.wgnp.general.request.Params._prepareUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

### gui.platform.wgnp.general.request.Params.encodePostData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

### gui.platform.wgnp.general.request.Params.getHash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.wgnp.general.request.AccountCountryParams — INHERITS → gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.general.request.Params — DECLARES_METHOD → gui.platform.wgnp.general.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params — DECLARES_METHOD → gui.platform.wgnp.general.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params — DECLARES_METHOD → gui.platform.wgnp.general.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params — DECLARES_METHOD → gui.platform.wgnp.general.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params — DECLARES_METHOD → gui.platform.wgnp.general.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:41Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
