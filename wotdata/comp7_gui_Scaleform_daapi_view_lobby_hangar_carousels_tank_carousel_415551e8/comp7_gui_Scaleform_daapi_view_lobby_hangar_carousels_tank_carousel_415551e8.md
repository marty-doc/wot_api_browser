# comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:13Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassTankCarousel", 
    "Comp7CarouselDataProvider", 
    "Comp7CarouselFilter", 
    "Comp7TankCarousel", 
    "absolute_import"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassTankCarousel__onBattlePassSettingsChanged", 
    "_BattlePassTankCarousel__onPointsUpdated", 
    "_BattlePassTankCarousel__onViewLoaded", 
    "_battlePassController", 
    "_dispose", 
    "_getFiltersPopoverAlias", 
    "_populate", 
    "_updateFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._updateFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7CarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInitialFilterVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._dispose (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._populate (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel._updateFilter (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.BattlePassTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7CarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7CarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel._getInitialFilterVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.tank_carousel.Comp7TankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:13Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
