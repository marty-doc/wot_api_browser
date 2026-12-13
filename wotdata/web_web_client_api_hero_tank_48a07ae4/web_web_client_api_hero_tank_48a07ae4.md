# web.web_client_api.hero_tank runtime API

- Module: web.web_client_api.hero_tank
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:14Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### web.web_client_api.hero_tank

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HeroTankWebApi", 
    "HeroTankWebApiMixin", 
    "absolute_import", 
    "vehicle", 
    "w2capi"
  ]
}

### web.web_client_api.hero_tank.HeroTankWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin"
  ]
}

### web.web_client_api.hero_tank.HeroTankWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApi"
}

### web.web_client_api.hero_tank.HeroTankWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HeroTankWebApiMixin__heroControl", 
    "getName", 
    "showPreview"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.hero_tank.HeroTankWebApiMixin.getName

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApiMixin"
}

### web.web_client_api.hero_tank.HeroTankWebApiMixin.showPreview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApiMixin"
}

### web.web_client_api.hero_tank.w2capi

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

- web.web_client_api.hero_tank.HeroTankWebApiMixin — DECLARES_METHOD → web.web_client_api.hero_tank.HeroTankWebApiMixin.getName (Runtime class dictionary)
- web.web_client_api.hero_tank.HeroTankWebApiMixin — DECLARES_METHOD → web.web_client_api.hero_tank.HeroTankWebApiMixin.showPreview (Runtime class dictionary)
- web.web_client_api.hero_tank.HeroTankWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.hero_tank.HeroTankWebApi — DECLARES_METHOD → web.web_client_api.hero_tank.HeroTankWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.hero_tank.HeroTankWebApi — INHERITS → web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin (Runtime class __bases__)
- web.web_client_api.hero_tank — IMPORTS → web.web_client_api.hero_tank.vehicle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:14Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
