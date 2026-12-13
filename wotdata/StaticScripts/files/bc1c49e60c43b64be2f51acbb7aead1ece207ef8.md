# Static script analysis

- Source: scripts/client/comp7_light/gui/prb_control/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 98f91fa99fd6916923f94e3cfb4eb73203f59b3e
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- registerComp7LightOthersPrbParams — function (line 4)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> comp7_light.gui.prb_control.storages.comp7_light_storage (IMPORTS, line 5)
- __init__ -> constants (IMPORTS, line 6)
- __init__ -> gui.prb_control.storages (IMPORTS, line 7)
- __init__ -> gui.shared.system_factory (IMPORTS, line 8)
- __init__ -> gui.impl.lobby.mode_selector.items (IMPORTS, line 9)
- __init__ -> gui.prb_control.prb_getters (IMPORTS, line 10)
- __init__ -> comp7_light.gui.comp7_light_constants (IMPORTS, line 11)
- __init__ -> constants (IMPORTS, line 12)
- __init__ -> gui.impl.gen.view_models.views.lobby.mode_selector.tooltips.mode_selector_tooltips_constants (IMPORTS, line 13)
- __init__ -> gui.shared.system_factory (IMPORTS, line 14)
- __init__ -> comp7_light_constants (IMPORTS, line 15)

## Function and method calls

- registerComp7LightOthersPrbParams -> registerModeSelectorTooltips (line 16)
- registerComp7LightOthersPrbParams -> registerPrbStorage (line 17)
- registerComp7LightOthersPrbParams -> makeQueueName (line 17)
- registerComp7LightOthersPrbParams -> Comp7LightStorage (line 17)
- registerComp7LightOthersPrbParams -> _PRB_TO_QUEUE.update (line 18)
- registerComp7LightOthersPrbParams -> _arenaBonusTypeByModeName.update (line 19)

## Attribute access

- ModeSelectorTooltipsConstants.COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO [LOAD] (line 16)
- QUEUE_TYPE.COMP7_LIGHT [LOAD] (line 17)
- _PRB_TO_QUEUE.update [LOAD] (line 18)
- PREBATTLE_TYPE.COMP7_LIGHT [LOAD] (line 18)
- QUEUE_TYPE.COMP7_LIGHT [LOAD] (line 18)
- _arenaBonusTypeByModeName.update [LOAD] (line 19)
- PREBATTLE_ACTION_NAME.COMP7_LIGHT [LOAD] (line 19)
- ARENA_BONUS_TYPE.COMP7_LIGHT [LOAD] (line 19)

## Control flow and exception handling


## Name references

- registerModeSelectorTooltips in registerComp7LightOthersPrbParams (line 16)
- ModeSelectorTooltipsConstants in registerComp7LightOthersPrbParams (line 16)
- registerPrbStorage in registerComp7LightOthersPrbParams (line 17)
- makeQueueName in registerComp7LightOthersPrbParams (line 17)
- QUEUE_TYPE in registerComp7LightOthersPrbParams (line 17)
- Comp7LightStorage in registerComp7LightOthersPrbParams (line 17)
- _PRB_TO_QUEUE in registerComp7LightOthersPrbParams (line 18)
- PREBATTLE_TYPE in registerComp7LightOthersPrbParams (line 18)
- QUEUE_TYPE in registerComp7LightOthersPrbParams (line 18)
- _arenaBonusTypeByModeName in registerComp7LightOthersPrbParams (line 19)
- PREBATTLE_ACTION_NAME in registerComp7LightOthersPrbParams (line 19)
- ARENA_BONUS_TYPE in registerComp7LightOthersPrbParams (line 19)
