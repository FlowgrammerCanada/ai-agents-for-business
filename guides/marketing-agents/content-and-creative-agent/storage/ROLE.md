# Storage and handoffs for Creative and Content

> For the AI builder. Follow the selected route in the [storage setup](SETUP.md).

**Read.** Use an assigned Product Marketer handoff, with the exact allowed wording, audience and action state.

**Save.** Save approved copy or its reference, channel, creative summary and review state. Keep assets in approved file storage. Use the role’s existing output contract and owner review. For Statebase, use an approved native handoff, with unrelated source material and credentials left out. Keep the full reviewable artifact where the owner can open it. File and existing-system routes use the same field map.

## Save and reopen your own result

Open an approved store first. Follow [the storage setup](SETUP.md) if you need to connect it. Use a native handoff from your own draft and review, not an answer file from the example folder. Use the approved project, role name, task ID, exact version and saved file path. Keep the original file.

If using the Python helper, run `python3 storage/statebase_adapter.py save-handoff --help` and `python3 storage/statebase_adapter.py read-handoff --help` from the role folder to see the available options. Use a new filename for the recovered copy. Open it and compare its task, version, decision and allowed use with your original. A new role should receive only the approved handoff and the new assignment’s own evidence.
