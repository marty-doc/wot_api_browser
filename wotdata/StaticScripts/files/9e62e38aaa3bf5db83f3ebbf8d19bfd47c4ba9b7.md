# Static script analysis

- Source: scripts/client/comp7_light/gui/impl/lobby/comp7_light_intro_screen.pyc
- Source type: loose
- Package: 
- SHA-1: 0e97a57c31500ff45d524b948ba4d1736d4c411a
- Status: **BYTECODE_DECOMPILED**
- Module: comp7_light_intro_screen

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7LightIntroScreen — class (line 13)
  - Bases: IntroScreen
- Comp7LightIntroScreen.__comp7LightController — assignment (line 14)
- Comp7LightIntroScreen._modeController — property (line 16)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._modelClazz — property (line 20)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._seasonStateClazz — property (line 24)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._yearStateClazz — property (line 28)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._seasonNameClazz — property (line 32)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._calendarDayTooltipID — property (line 36)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightIntroScreen._onLoaded — method (line 40)
  - Arguments: self

## Imports and inheritance

- comp7_light_intro_screen -> __future__ (IMPORTS, line 2)
- comp7_light_intro_screen -> comp7_core.gui.impl.lobby.intro_screen (IMPORTS, line 3)
- comp7_light_intro_screen -> comp7_light.gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 4)
- comp7_light_intro_screen -> comp7_light.gui.impl.gen.view_models.views.lobby.intro_screen_model (IMPORTS, line 5)
- comp7_light_intro_screen -> comp7_light.gui.impl.gen.view_models.views.lobby.season_model (IMPORTS, line 6)
- comp7_light_intro_screen -> comp7_light.gui.impl.gen.view_models.views.lobby.year_model (IMPORTS, line 7)
- comp7_light_intro_screen -> comp7_light.gui.impl.gen.view_models.views.lobby.enums (IMPORTS, line 8)
- comp7_light_intro_screen -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_gui_helper (IMPORTS, line 9)
- comp7_light_intro_screen -> helpers (IMPORTS, line 10)
- comp7_light_intro_screen -> skeletons.gui.game_control (IMPORTS, line 11)
- comp7_light_intro_screen.Comp7LightIntroScreen -> IntroScreen (INHERITS, line 13)

## Function and method calls

- Comp7LightIntroScreen -> dependency.descriptor (line 14)
- Comp7LightIntroScreen._onLoaded -> updateComp7LightLastSeason (line 41)

## Attribute access

- dependency.descriptor [LOAD] (line 14)
- self.__comp7LightController [LOAD] (line 18)
- COMP7_LIGHT_TOOLTIPS.COMP7_LIGHT_CALENDAR_DAY_INFO [LOAD] (line 38)

## Control flow and exception handling

- RETURN in Comp7LightIntroScreen._modeController (line 18)
- RETURN in Comp7LightIntroScreen._modelClazz (line 22)
- RETURN in Comp7LightIntroScreen._seasonStateClazz (line 26)
- RETURN in Comp7LightIntroScreen._yearStateClazz (line 30)
- RETURN in Comp7LightIntroScreen._seasonNameClazz (line 34)
- RETURN in Comp7LightIntroScreen._calendarDayTooltipID (line 38)

## Name references

- dependency in Comp7LightIntroScreen (line 14)
- IComp7LightController in Comp7LightIntroScreen (line 14)
- self in Comp7LightIntroScreen._modeController (line 18)
- IntroScreenModel in Comp7LightIntroScreen._modelClazz (line 22)
- SeasonState in Comp7LightIntroScreen._seasonStateClazz (line 26)
- YearState in Comp7LightIntroScreen._yearStateClazz (line 30)
- SeasonName in Comp7LightIntroScreen._seasonNameClazz (line 34)
- COMP7_LIGHT_TOOLTIPS in Comp7LightIntroScreen._calendarDayTooltipID (line 38)
- updateComp7LightLastSeason in Comp7LightIntroScreen._onLoaded (line 41)
