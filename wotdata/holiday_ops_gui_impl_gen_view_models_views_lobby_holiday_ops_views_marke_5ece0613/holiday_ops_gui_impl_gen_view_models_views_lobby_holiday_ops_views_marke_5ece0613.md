# holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model runtime API

- Module: holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:57Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IconBonusModel", 
    "RewardsModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsReceived", 
    "setIsReceived"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel.getIsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel.setIsReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel.getIcon (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel.setIcon (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel.getIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel.setIsReceived (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.marketplace.rewards_model.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:57Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
