# Static script analysis

- Source: scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_ammo_setup_view.py
- Source type: loose
- Package: 
- SHA-1: 4043dada44ac32a09f6c5af8add2060bfe64af02
- Status: **SOURCE_PARSED**
- Module: ext_ammo_setup_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ExtAmmoSetupView — class (line 4)
  - Bases: AmmunitionSetupViewModel
- ExtAmmoSetupView.__slots__ — assignment (line 5)
- ExtAmmoSetupView.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=5)
- ExtAmmoSetupView._initialize — method (line 10)
  - Arguments: self

## Imports and inheritance

- ext_ammo_setup_view -> gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model (IMPORTS, line 2)
- ext_ammo_setup_view.ExtAmmoSetupView -> AmmunitionSetupViewModel (INHERITS, line 4)

## Function and method calls

- ExtAmmoSetupView.__init__ -> super().__init__ (line 8)
- ExtAmmoSetupView.__init__ -> super (line 8)
- ExtAmmoSetupView._initialize -> super()._initialize (line 11)
- ExtAmmoSetupView._initialize -> super (line 11)
- ExtAmmoSetupView._initialize -> self._addCommand (line 12)

## Attribute access

- super().__init__ [LOAD] (line 8)
- super()._initialize [LOAD] (line 11)
- self.onSwitch [STORE] (line 12)
- self._addCommand [LOAD] (line 12)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ExtAmmoSetupView._initialize (line 12)

## Name references

- super in ExtAmmoSetupView.__init__ (line 8)
- ExtAmmoSetupView in ExtAmmoSetupView.__init__ (line 8)
- self in ExtAmmoSetupView.__init__ (line 8)
- properties in ExtAmmoSetupView.__init__ (line 8)
- commands in ExtAmmoSetupView.__init__ (line 8)
- super in ExtAmmoSetupView._initialize (line 11)
- ExtAmmoSetupView in ExtAmmoSetupView._initialize (line 11)
- self in ExtAmmoSetupView._initialize (line 11)
- self in ExtAmmoSetupView._initialize (line 12)
- self in ExtAmmoSetupView._initialize (line 12)
