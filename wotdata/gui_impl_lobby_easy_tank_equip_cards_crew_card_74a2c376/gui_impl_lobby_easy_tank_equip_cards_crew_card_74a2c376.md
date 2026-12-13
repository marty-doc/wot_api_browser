# gui.impl.lobby.easy_tank_equip.cards.crew_card runtime API

- Module: gui.impl.lobby.easy_tank_equip.cards.crew_card
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:58:30Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.cards.crew_card

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "CrewCard", 
    "CrewPreset", 
    "CrewPresetModel", 
    "nations", 
    "setTankmanModel", 
    "setTmanSkillsModel", 
    "typing"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fillPresetModel", 
    "fillSlotInfoModel", 
    "getPresetModel", 
    "updatePresetModelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.fillSlotInfoModel

- Kind: method
- Signature: (cls, model, slotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.updatePresetModelPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPreset", 
    "_onPricesUpdated"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CrewPreset__fillPresetTankmenModel", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset._CrewPreset__fillPresetTankmenModel

- Kind: method
- Signature: (cls, model, presetInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getRecruitsCount", 
    "getTankmen", 
    "getTankmenType", 
    "getType", 
    "setRecruitsCount", 
    "setTankmen", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getRecruitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getTankmenType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setRecruitsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setTankmen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel"
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.setTankmanModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.easy_tank_equip.cards.crew_card.setTmanSkillsModel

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

- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.BasePreset — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getRecruitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getTankmenType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setRecruitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel.setType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPresetModel — INHERITS → gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset._CrewPreset__fillPresetTankmenModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.crew_card.CrewPreset — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.crew_card — IMPORTS → nations (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.cards.crew_card — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:30Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 36 relationships.
