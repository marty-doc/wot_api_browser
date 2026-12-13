# gui.Scaleform.daapi.view.lobby.goodie_info_window runtime API

- Module: gui.Scaleform.daapi.view.lobby.goodie_info_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:05Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.goodie_info_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GoodieInfoMeta", 
    "GoodieInfoWindow", 
    "IGoodiesCache", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.as_setInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "goodiesCache", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.GoodieInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.goodie_info_window.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.goodie_info_window — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:05Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 23 relationships.
