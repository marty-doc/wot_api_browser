# web.client_web_api.exchange runtime API

- Module: web.client_web_api.exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:09Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### web.client_web_api.exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "C2WHandler", 
    "EXCHANGE_RATE_TYPES", 
    "IExchangeRatesWithDiscountsProvider", 
    "PersonalExchangeRatesDiscountsEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

### web.client_web_api.exchange.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.exchange.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PersonalExchangeRatesDiscountsEventHandler__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsEventHandler__sendNotify", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

### web.client_web_api.exchange.c2w

- Kind: function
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

- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_METHOD → web.client_web_api.exchange.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler — DECLARES_PROPERTY → web.client_web_api.exchange.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.exchange.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler — DECLARES_METHOD → web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.init (Runtime class dictionary)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.exchange — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:09Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
