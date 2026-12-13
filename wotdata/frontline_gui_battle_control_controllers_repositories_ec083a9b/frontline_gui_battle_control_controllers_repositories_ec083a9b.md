# frontline.gui.battle_control.controllers.repositories runtime API

- Module: frontline.gui.battle_control.controllers.repositories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:24Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.repositories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "EpicShotsResultSoundsController", 
    "FLAppearanceCacheController", 
    "FLControllersRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "dyn_squad_functional", 
    "epic_maps_ctrl", 
    "epic_missions_ctrl", 
    "epic_team_bases_ctrl", 
    "frontline_respawn_ctrl", 
    "game_notification_ctrl", 
    "perk_ctrl", 
    "progress_circle_ctrl", 
    "registerBattleControllerRepo", 
    "registerFLBattleRepositories"
  ]
}

### frontline.gui.battle_control.controllers.repositories.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDestructibleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

### frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController.getDestructibleHitResultSound

- Kind: method
- Signature: (self, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController"
}

### frontline.gui.battle_control.controllers.repositories.FLAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.FLControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.FLControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

### frontline.gui.battle_control.controllers.repositories.registerBattleControllerRepo

- Kind: function
- Signature: (guiType, repoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.battle_control.controllers.repositories.registerFLBattleRepositories

- Kind: function
- Signature: ()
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

- frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController.getDestructibleHitResultSound (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories.FLAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories.FLControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories.FLControllersRepository.create (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.addController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.addViewController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.create (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.destroy (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — DECLARES_METHOD → frontline.gui.battle_control.controllers.repositories._ControllersRepository.getController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → frontline.gui.battle_control.controllers.frontline_respawn_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.epic_maps_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.epic_missions_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.epic_team_bases_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.game_notification_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories — IMPORTS → gui.battle_control.controllers.progress_circle_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:35Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 25 relationships.
