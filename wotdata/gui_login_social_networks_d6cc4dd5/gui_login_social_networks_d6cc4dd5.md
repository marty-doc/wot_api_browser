# gui.login.social_networks runtime API

- Module: gui.login.social_networks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:36Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.login.social_networks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DataServer", 
    "Manager", 
    "RequestHandler", 
    "SOCIAL_NETWORKS", 
    "WebBridge"
  ]
}

### gui.login.social_networks.Manager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "getAvailableSocialNetworks", 
    "init", 
    "initiateSocialLogin"
  ], 
  "bases": [
    "gui.login.Manager.Manager"
  ]
}

### gui.login.social_networks.Manager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.Manager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.Manager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/social_networks/Manager.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.social_networks.SOCIAL_NETWORKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FACEBOOK", 
    "GOOGLE", 
    "NAVER", 
    "ODNOKLASSNIKI", 
    "TWITTER", 
    "VKONTAKTE", 
    "WGNI", 
    "YAHOO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.login.social_networks.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.init (Runtime class dictionary)
- gui.login.social_networks.Manager — DECLARES_METHOD → gui.login.social_networks.Manager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager — INHERITS → gui.login.Manager.Manager (Runtime class __bases__)
- gui.login.social_networks.SOCIAL_NETWORKS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.social_networks — IMPORTS → gui.login.social_networks.DataServer (Runtime module namespace reference)
- gui.login.social_networks — IMPORTS → gui.login.social_networks.RequestHandler (Runtime module namespace reference)
- gui.login.social_networks — IMPORTS → gui.login.social_networks.WebBridge (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:36Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
