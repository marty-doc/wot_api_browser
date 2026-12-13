# gui.impl.lobby.tank_setup.frontline.ammunition_panel runtime API

- Module: gui.impl.lobby.tank_setup.frontline.ammunition_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:50Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.frontline.ammunition_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FrontlineAmmunitionPanelView", 
    "HangarAmmunitionPanelView", 
    "R"
  ]
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:50Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
