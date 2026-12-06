# Save with files or Statebase

**Best first run: files.** Ask the AI for a draft and save it as a file. You can reopen that file later or share a reviewed copy with another role. No coding, Python, terminal or Statebase account is required for the exercise.

## Get a Statebase key

Get a Statebase key from [statebase.dev](https://statebase.dev) if you want to use it. The key is optional. Keep it private; don’t paste it into AI chat or show it on a shared screen.

To connect a store, use a scoped app key through approved secret storage. An owner or master key can manage the store; keep it to yourself. Try saving and reopening a fictional result before using real work. If you can’t connect, continue with files. Export anything you want to keep before the key expires.

If `api.statebase.dev` shows “not found” in a browser, that’s normal. That address is for software, not where you claim the key.

## Already use Statebase?

Use an existing approved connection and ask the AI to start with one record it may read. Confirm the record, version and where a draft can be saved. Use the [role mapping](ROLE.md) for kit-compatible records. Don’t ask a chat-only tool to open a file on your computer or connect with a private key; give it an allowed export or excerpt instead. Do not put passwords or keys in the saved role.

## Optional: set up a separate practice store yourself

These steps are for someone comfortable with a **terminal** (Terminal on macOS; PowerShell on Windows). They use Python 3 to run the small helper included with this role, not to install a package. **This creates a separate developer practice store. It does not redeem a Statebase key.** If you want the event key, use the browser steps above.

1. Check for Python 3 by typing `python3 --version` on macOS or Linux, or `py -3 --version` on Windows, and pressing Enter. If you don’t see a Python 3 version, use files for now or ask for help.
2. Open the folder for your chosen role. In the terminal, type `cd ` and the full path to that folder in quotes, then press Enter. You should be in the folder containing `storage`. Run the lines below **one at a time**. On Windows replace `python3` with `py -3`.

| Line | What it does |
| --- | --- |
| `python3 storage/statebase_adapter.py setup create` | Makes a separate empty practice store. Save the starter key it prints; don’t share it. |
| `python3 storage/statebase_adapter.py setup claim` | Registers the practice store you just made. Enter **that starter key**, not your event key. Save the two keys it returns privately. |
| `python3 storage/statebase_adapter.py setup configure` | Enter the private owner key and the app key when asked. It sets what the app key can read and save in the empty practice store. |
| `python3 storage/statebase_adapter.py check-access` | Enter only the scoped app key when asked. A successful check means it can read the practice list. It does not mean you have saved a result yet. |

Run privately, with screen sharing and recording off. If a command fails or times out, stop and use the files route. Do not keep creating stores or expose keys while troubleshooting.

## For the AI builder

Agree on the source and save location separately. Use only the owner-approved path, request and inputs. If Statebase is selected, never ask for credentials in chat. Use the [role mapping](ROLE.md) and [helper](statebase_adapter.py) only with an authorized, scoped connection. For a custom Statebase record, use an approved export, or have the owner run `read-json` with the exact path and a safe output location. For one approved native record, use `read-existing` or `read-handoff` as applicable. Check both read and any authorized write with fictional data, and confirm by reopening the exact project, task ID and version. Keep corrections separate and preserve review status. If a system already in use is read-only, save the draft as a file instead. Never turn on live updates from this guide.

[Statebase Quickstart](https://statebase.dev/docs/quickstart) · [HTTP API](https://statebase.dev/statebase-api-reference.html) · [Portability and export](https://statebase.dev/docs/portability)
