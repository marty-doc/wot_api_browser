# -*- coding: utf-8 -*-
from __future__ import print_function

"""Shared reader/writer for the application's include/config.json."""

import json
import os
import tempfile


class AppConfig(object):

    def __init__(self, config_path):
        self.config_path = os.path.realpath(os.path.abspath(config_path))
        self.base_dir = os.path.dirname(self.config_path)
        self.data = {}
        self.load()

    def load(self):
        try:
            with open(self.config_path, 'rb') as stream:
                raw = stream.read()
            value = json.loads(raw.decode('utf-8'))
            if isinstance(value, dict):
                self.data = value
        except Exception:
            if not isinstance(self.data, dict):
                self.data = {}
        if not isinstance(self.data.get('paths'), dict):
            self.data['paths'] = {}
        if not isinstance(self.data.get('user_settings'), dict):
            self.data['user_settings'] = {}
        return self.data

    def get_path(self, key, default=None):
        self.load()
        value = self.data.get('paths', {}).get(key, default)
        if not value:
            return value
        value = os.path.expanduser(os.path.expandvars(value))
        if not os.path.isabs(value):
            value = os.path.join(self.base_dir, value)
        return os.path.normpath(os.path.abspath(value))

    def get_user_settings(self):
        self.load()
        return dict(self.data.get('user_settings', {}))

    def update_user_settings(self, values):
        self.load()
        current = self.data.get('user_settings', {})
        current.update(values)
        self.data['user_settings'] = current
        parent = os.path.dirname(self.config_path)
        if not os.path.isdir(parent):
            os.makedirs(parent)
        descriptor, temp_path = tempfile.mkstemp(
            prefix='.config_', suffix='.tmp', dir=parent)
        try:
            stream = os.fdopen(descriptor, 'wb')
            try:
                payload = json.dumps(
                    self.data, indent=2, sort_keys=True, ensure_ascii=False)
                stream.write(payload.encode('utf-8'))
                stream.flush()
            finally:
                stream.close()
            backup_path = self.config_path + '.bak'
            had_original = os.path.exists(self.config_path)
            if had_original:
                if os.path.exists(backup_path):
                    os.remove(backup_path)
                os.rename(self.config_path, backup_path)
            try:
                os.rename(temp_path, self.config_path)
                temp_path = None
                if os.path.exists(backup_path):
                    os.remove(backup_path)
            except Exception:
                if had_original and os.path.exists(backup_path):
                    if os.path.exists(self.config_path):
                        os.remove(self.config_path)
                    os.rename(backup_path, self.config_path)
                raise
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
        return dict(current)
