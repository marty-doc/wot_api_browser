# Static script analysis

- Source: scripts/client/comp7_light/gui/battle_control/arena_info/squad_finder.py
- Source type: loose
- Package: 
- SHA-1: 0ce123a71fe6200f0546ae3562818f130cb2c0f9
- Status: **SOURCE_PARSED**
- Module: squad_finder

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7LightTeamScopeNumberingFinder — class (line 6)
  - Bases: TeamScopeNumberingFinder
- Comp7LightTeamScopeNumberingFinder.__slots__ — assignment (line 7)
- Comp7LightTeamScopeNumberingFinder._getSquadRange — classmethod (line 9)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())

## Imports and inheritance

- squad_finder -> __future__ (IMPORTS, line 2)
- squad_finder -> future.utils (IMPORTS, line 3)
- squad_finder -> gui.battle_control.arena_info.squad_finder (IMPORTS, line 4)
- squad_finder.Comp7LightTeamScopeNumberingFinder -> TeamScopeNumberingFinder (INHERITS, line 6)

## Function and method calls

- Comp7LightTeamScopeNumberingFinder._getSquadRange -> lrange (line 11)

## Attribute access


## Control flow and exception handling

- RETURN in Comp7LightTeamScopeNumberingFinder._getSquadRange (line 11)

## Name references

- lrange in Comp7LightTeamScopeNumberingFinder._getSquadRange (line 11)
