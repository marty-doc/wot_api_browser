# Static script analysis

- Source: scripts/client/gui/impl/lobby/account_completion/common/name_presenter.py
- Source type: loose
- Package: 
- SHA-1: afec1f163a20e21891fe60135c12e56659ed5df8
- Status: **SOURCE_PARSED**
- Module: name_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ValidationRequestWrapper — class (line 10)
  - Bases: object
- ValidationRequestWrapper.__slots__ — assignment (line 11)
- ValidationRequestWrapper._wgnpDemoAccCtrl — assignment (line 12)
- ValidationRequestWrapper._instances — assignment (line 13)
- ValidationRequestWrapper.__init__ — method (line 15)
  - Arguments: self
- ValidationRequestWrapper.process — method (line 19)
  - Arguments: self; name; callback
  - Decorators: Name(id='wg_async', ctx=Load())
- ValidationRequestWrapper.process.response — assignment (line 22)
- ValidationRequestWrapper.dispose — method (line 27)
  - Arguments: self
- ValidationRequestWrapper.create — staticmethod (line 30)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ValidationRequestWrapper.utilize — staticmethod (line 36)
  - Arguments: wrapper
  - Decorators: Name(id='staticmethod', ctx=Load())

## Imports and inheritance

- name_presenter -> typing (IMPORTS, line 2)
- name_presenter -> wg_async (IMPORTS, line 3)
- name_presenter -> helpers (IMPORTS, line 4)
- name_presenter -> skeletons.gui.platform.wgnp_controllers (IMPORTS, line 5)
- name_presenter -> typing (IMPORTS, line 7)
- name_presenter -> gui.platform.wgnp.demo_account.request (IMPORTS, line 8)
- name_presenter.ValidationRequestWrapper -> object (INHERITS, line 10)

## Function and method calls

- ValidationRequestWrapper -> dependency.descriptor (line 12)
- ValidationRequestWrapper -> list (line 13)
- ValidationRequestWrapper.__init__ -> super().__init__ (line 16)
- ValidationRequestWrapper.__init__ -> super (line 16)
- ValidationRequestWrapper.process -> wg_await (line 22)
- ValidationRequestWrapper.process -> self._wgnpDemoAccCtrl.validateNickname (line 22)
- ValidationRequestWrapper.process -> callback (line 24)
- ValidationRequestWrapper.process -> ValidationRequestWrapper.utilize (line 25)
- ValidationRequestWrapper.create -> ValidationRequestWrapper._instances.pop (line 33)
- ValidationRequestWrapper.create -> ValidationRequestWrapper (line 34)
- ValidationRequestWrapper.utilize -> ValidationRequestWrapper._instances.append (line 39)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 6)
- dependency.descriptor [LOAD] (line 12)
- super().__init__ [LOAD] (line 16)
- self._isDisposed [STORE] (line 17)
- self._isDisposed [STORE] (line 21)
- self._wgnpDemoAccCtrl.validateNickname [LOAD] (line 22)
- self._wgnpDemoAccCtrl [LOAD] (line 22)
- self._isDisposed [LOAD] (line 23)
- ValidationRequestWrapper.utilize [LOAD] (line 25)
- self._isDisposed [STORE] (line 28)
- ValidationRequestWrapper._instances [LOAD] (line 32)
- ValidationRequestWrapper._instances.pop [LOAD] (line 33)
- ValidationRequestWrapper._instances [LOAD] (line 33)
- ValidationRequestWrapper._instances [LOAD] (line 38)
- ValidationRequestWrapper._instances.append [LOAD] (line 39)
- ValidationRequestWrapper._instances [LOAD] (line 39)

## Control flow and exception handling

- IF in name_presenter (line 6)
- ATTRIBUTE_ASSIGNMENT in ValidationRequestWrapper.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in ValidationRequestWrapper.process (line 21)
- YIELD in ValidationRequestWrapper.process (line 22)
- IF in ValidationRequestWrapper.process (line 23)
- ATTRIBUTE_ASSIGNMENT in ValidationRequestWrapper.dispose (line 28)
- IF in ValidationRequestWrapper.create (line 32)
- RETURN in ValidationRequestWrapper.create (line 33)
- RETURN in ValidationRequestWrapper.create (line 34)
- IF in ValidationRequestWrapper.utilize (line 38)

## Name references

- typing in name_presenter (line 6)
- dependency in ValidationRequestWrapper (line 12)
- IWGNPDemoAccRequestController in ValidationRequestWrapper (line 12)
- list in ValidationRequestWrapper (line 13)
- super in ValidationRequestWrapper.__init__ (line 16)
- ValidationRequestWrapper in ValidationRequestWrapper.__init__ (line 16)
- self in ValidationRequestWrapper.__init__ (line 16)
- self in ValidationRequestWrapper.__init__ (line 17)
- False in ValidationRequestWrapper.__init__ (line 17)
- self in ValidationRequestWrapper.process (line 21)
- False in ValidationRequestWrapper.process (line 21)
- wg_await in ValidationRequestWrapper.process (line 22)
- self in ValidationRequestWrapper.process (line 22)
- name in ValidationRequestWrapper.process (line 22)
- self in ValidationRequestWrapper.process (line 23)
- callback in ValidationRequestWrapper.process (line 24)
- response in ValidationRequestWrapper.process (line 24)
- ValidationRequestWrapper in ValidationRequestWrapper.process (line 25)
- self in ValidationRequestWrapper.process (line 25)
- self in ValidationRequestWrapper.dispose (line 28)
- True in ValidationRequestWrapper.dispose (line 28)
- ValidationRequestWrapper in ValidationRequestWrapper.create (line 32)
- ValidationRequestWrapper in ValidationRequestWrapper.create (line 33)
- ValidationRequestWrapper in ValidationRequestWrapper.create (line 34)
- wrapper in ValidationRequestWrapper.utilize (line 38)
- ValidationRequestWrapper in ValidationRequestWrapper.utilize (line 38)
- ValidationRequestWrapper in ValidationRequestWrapper.utilize (line 39)
- wrapper in ValidationRequestWrapper.utilize (line 39)
