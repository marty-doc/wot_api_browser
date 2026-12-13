# platform runtime API

- Module: platform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:20Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### platform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "DEV_NULL", 
    "_abspath", 
    "_architecture_split", 
    "_bcd2str", 
    "_default_architecture", 
    "_dist_try_harder", 
    "_follow_symlinks", 
    "_ironpython26_sys_version_parser", 
    "_ironpython_sys_version_parser", 
    "_java_getprop", 
    "_libc_search", 
    "_lsb_release_version", 
    "_mac_ver_gestalt", 
    "_mac_ver_lookup", 
    "_mac_ver_xml", 
    "_node", 
    "_norm_version", 
    "_parse_release_file", 
    "_platform", 
    "_platform_cache", 
    "_popen", 
    "_pypy_sys_version_parser", 
    "_release_filename", 
    "_release_version", 
    "_supported_dists", 
    "_sys_version", 
    "_sys_version_cache", 
    "_sys_version_parser", 
    "_syscmd_file", 
    "_syscmd_uname", 
    "_syscmd_ver", 
    "_uname_cache", 
    "_ver_output", 
    "_win32_getvalue", 
    "architecture", 
    "dist", 
    "java_ver", 
    "libc_ver", 
    "linux_distribution", 
    "mac_ver", 
    "machine", 
    "node", 
    "os", 
    "platform", 
    "popen", 
    "processor", 
    "python_branch", 
    "python_build", 
    "python_compiler", 
    "python_implementation", 
    "python_revision", 
    "python_version", 
    "python_version_tuple", 
    "re", 
    "release", 
    "string", 
    "sys", 
    "system", 
    "system_alias", 
    "uname", 
    "version", 
    "win32_ver"
  ]
}

### platform.DEV_NULL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### platform._abspath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._architecture_split

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

split(string[, maxsplit = 0])  --> list.
    Split string by the occurrences of pattern.

Attributes JSON:
{
  "callable": true
}

### platform._bcd2str

- Kind: function
- Signature: (bcd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._dist_try_harder

- Kind: function
- Signature: (distname, version, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._follow_symlinks

- Kind: function
- Signature: (filepath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._java_getprop

- Kind: function
- Signature: (name, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._mac_ver_gestalt

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._mac_ver_lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._mac_ver_xml

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._node

- Kind: function
- Signature: (default=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._norm_version

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._parse_release_file

- Kind: function
- Signature: (firstline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._platform

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._popen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "bufsize", 
    "close", 
    "mode", 
    "pipe", 
    "read", 
    "readlines", 
    "tmpfile"
  ], 
  "bases": []
}

### platform._popen.close

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen"
}

### platform._popen.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen"
}

### platform._popen.readlines

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "platform._popen"
}

### platform._sys_version

- Kind: function
- Signature: (sys_version=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._syscmd_file

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._syscmd_uname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._syscmd_ver

- Kind: function
- Signature: (system=, release=, version=, supported_platforms=('win32', 'win16', 'dos', 'os2'))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform._win32_getvalue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.architecture

- Kind: function
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, bits=, linkage=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.dist

- Kind: function
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks')
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.java_ver

- Kind: function
- Signature: (release=, vendor=, vminfo=('', '', ''), osinfo=('', '', ''))
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.libc_ver

- Kind: function
- Signature: (executable=D:\Denis\World_of_Tanks_EU\win64\WorldOfTanks.exe, lib=, version=, chunksize=2048)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.linux_distribution

- Kind: function
- Signature: (distname=, version=, id=, supported_dists=('SuSE', 'debian', 'fedora', 'redhat', 'centos', 'mandrake', 'mandriva', 'rocks', full_distribution_name=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.mac_ver

- Kind: function
- Signature: (release=, versioninfo=('', '', ''), machine=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.machine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.node

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.platform

- Kind: function
- Signature: (aliased=0, terse=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.popen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.processor

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_branch

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_build

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_compiler

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_implementation

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_revision

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_version

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.python_version_tuple

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.release

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.system

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.system_alias

- Kind: function
- Signature: (system, release, version)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.uname

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.version

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### platform.win32_ver

- Kind: function
- Signature: (release=, version=, csd=, ptype=)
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

- platform._popen — DECLARES_METHOD → platform._popen.close (Runtime class dictionary)
- platform._popen — DECLARES_METHOD → platform._popen.read (Runtime class dictionary)
- platform._popen — DECLARES_METHOD → platform._popen.readlines (Runtime class dictionary)
- platform — IMPORTS → os (Runtime module namespace reference)
- platform — IMPORTS → re (Runtime module namespace reference)
- platform — IMPORTS → string (Runtime module namespace reference)
- platform — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:20Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 7 relationships.
