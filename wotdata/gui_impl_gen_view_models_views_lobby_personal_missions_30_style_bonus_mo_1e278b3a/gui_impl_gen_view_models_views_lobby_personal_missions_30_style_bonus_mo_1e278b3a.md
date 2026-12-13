# gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:22:15Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IconBonusModel", 
    "StyleBonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel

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

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STYLE_3D_REWARD_NAME", 
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel"
}

### gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.personal_missions_30.style_bonus_model.StyleBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:51:13Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
