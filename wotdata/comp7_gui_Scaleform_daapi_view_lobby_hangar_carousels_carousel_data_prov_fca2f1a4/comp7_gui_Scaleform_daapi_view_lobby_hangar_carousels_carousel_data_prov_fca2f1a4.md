# comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:03Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattlePassCarouselDataProvider", 
    "Comp7CarouselDataProvider", 
    "absolute_import"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildVehicle", 
    "_isBattlePassHidden", 
    "battlePassController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/carousel_data_provider.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/carousel_data_provider.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.Comp7CarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.Comp7CarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:03Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
