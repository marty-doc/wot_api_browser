# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:16Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "RespawnHUDClientModel", 
    "TextClientModel", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "battleOverHeader", 
    "battleOverSound", 
    "battleOverSubheader", 
    "dynamicRespawnHeader", 
    "dynamicRespawnSound", 
    "dynamicRespawnSubheader", 
    "getBattleOverHeader", 
    "getBattleOverSubheader", 
    "getDynamicRespawnHeader", 
    "getDynamicRespawnSubheader", 
    "getStaticRespawnHeader", 
    "getStaticRespawnSubheader", 
    "showLivesInAlliesList", 
    "showLivesInTankPanel", 
    "staticRespawnHeader", 
    "staticRespawnSound", 
    "staticRespawnSubheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnSubheader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPluralText", 
    "_getText"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getPluralText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel"
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getText

- Kind: method
- Signature: (self, templateKey, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel — DECLARES_METHOD → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:16Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
