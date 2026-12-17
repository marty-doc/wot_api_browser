# account_helpers.trade_in runtime API

- Module: account_helpers.trade_in
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:30Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### account_helpers.trade_in

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountCommands", 
    "TradeIn", 
    "_SECONDS_IN_DAY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "time", 
    "typing"
  ]
}

### account_helpers.trade_in.TradeIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onCmdResponseReceived", 
    "addTokenDev", 
    "removeTokenDev", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.trade_in.TradeIn._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.trade_in.TradeIn", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.trade_in.TradeIn.addTokenDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.trade_in.TradeIn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "expiryTimeOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "86400"
    ], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.trade_in.TradeIn.removeTokenDev

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.trade_in.TradeIn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.trade_in.TradeIn.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.trade_in.TradeIn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.trade_in._SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.trade_in._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.trade_in.TradeIn — DECLARES_METHOD → account_helpers.trade_in.TradeIn._onCmdResponseReceived (Runtime class dictionary)
- account_helpers.trade_in.TradeIn — DECLARES_METHOD → account_helpers.trade_in.TradeIn.addTokenDev (Runtime class dictionary)
- account_helpers.trade_in.TradeIn — DECLARES_METHOD → account_helpers.trade_in.TradeIn.removeTokenDev (Runtime class dictionary)
- account_helpers.trade_in.TradeIn — DECLARES_METHOD → account_helpers.trade_in.TradeIn.setAccount (Runtime class dictionary)
- account_helpers.trade_in.TradeIn — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.trade_in — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.trade_in — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.trade_in — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.trade_in — IMPORTS → time (Runtime module namespace reference)
- account_helpers.trade_in — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:30Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
