# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/constants/dialog_presets.py
- Source type: loose
- Package: 
- SHA-1: 793ce80a4731d9715c392322c2e71a09d5377b88
- Status: **SOURCE_PARSED**
- Module: dialog_presets

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DialogPresets — class (line 4)
  - Bases: ViewModel
- DialogPresets.__slots__ — assignment (line 5)
- DialogPresets.QUIT_GAME — assignment (line 6)
- DialogPresets.ERROR — assignment (line 7)
- DialogPresets.WARNING — assignment (line 8)
- DialogPresets.INFO — assignment (line 9)
- DialogPresets.BLUEPRINTS_CONVERSION — assignment (line 10)
- DialogPresets.MAPS_BLACKLIST — assignment (line 11)
- DialogPresets.TROPHY_DEVICE_UPGRADE — assignment (line 12)
- DialogPresets.BUY_BATTLE_PASS — assignment (line 13)
- DialogPresets.CUSTOMIZATION_INSTALL_BOUND — assignment (line 14)
- DialogPresets.DEFAULT — assignment (line 15)
- DialogPresets.__init__ — method (line 17)
  - Arguments: self; properties; commands
  - Defaults: Num(n=0); Num(n=0)
- DialogPresets._initialize — method (line 20)
  - Arguments: self

## Imports and inheritance

- dialog_presets -> frameworks.wulf (IMPORTS, line 2)
- dialog_presets.DialogPresets -> ViewModel (INHERITS, line 4)

## Function and method calls

- DialogPresets.__init__ -> super().__init__ (line 18)
- DialogPresets.__init__ -> super (line 18)
- DialogPresets._initialize -> super()._initialize (line 21)
- DialogPresets._initialize -> super (line 21)

## Attribute access

- super().__init__ [LOAD] (line 18)
- super()._initialize [LOAD] (line 21)

## Control flow and exception handling


## Name references

- super in DialogPresets.__init__ (line 18)
- DialogPresets in DialogPresets.__init__ (line 18)
- self in DialogPresets.__init__ (line 18)
- properties in DialogPresets.__init__ (line 18)
- commands in DialogPresets.__init__ (line 18)
- super in DialogPresets._initialize (line 21)
- DialogPresets in DialogPresets._initialize (line 21)
- self in DialogPresets._initialize (line 21)
