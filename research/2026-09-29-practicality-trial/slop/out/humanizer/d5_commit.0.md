Fix crash in load_config when config file is empty

yaml.safe_load returns None for an empty file, so load_config in
src/config.py failed on the first attribute access. load_config now
treats an empty file as an empty dict, so defaults apply as they would
for a config with no keys set.

Adds a regression test covering the empty-file case.

Fixes #214
