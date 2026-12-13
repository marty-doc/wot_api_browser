# gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:10Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassTankCarousel", 
    "RankedCarouselDataProvider", 
    "RankedCarouselFilter", 
    "RankedTankCarousel", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._updateFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RankedCarouselDataProvider__rankedController", 
    "_buildVehicle", 
    "_isSuitableForQueue", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._isSuitableForQueue

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselFilter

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getFilters", 
    "_getInitialFilterVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.BattlePassTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedCarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.ranked.tank_carousel.RankedTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:10Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
